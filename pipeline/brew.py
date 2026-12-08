#!/usr/bin/env python3
"""Morning Brew builder: one script, one right answer per step.

  fetch (Karakeep) -> enrich -> one writer call per item -> validate -> lint
  -> render -> gate -> publish -> live check

Usage:
  uv run pipeline/brew.py                          # yesterday, Europe/Warsaw
  uv run pipeline/brew.py --date 2026-10-27
  uv run pipeline/brew.py --date 2026-10-27 --dry-run
  uv run pipeline/brew.py --date 2026-10-27 --resume
  uv run pipeline/brew.py --model deepseek-v4.1-flash-ollama   # override the writer

Every credential comes from the environment (see pipeline/README.md). Nothing in this
file, the config or the repo holds a key.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from lib import item as itemlib  # noqa: E402
from lib import links as linklib  # noqa: E402
from lib import publish  # noqa: E402
from lib.config import ConfigError, expand, load_config, require_env  # noqa: E402
from lib.model import ModelError, Writer, extract_json  # noqa: E402
from plumbing import tags as taglib  # noqa: E402

PROMPTS = HERE / "prompts"
TZ = ZoneInfo("Europe/Warsaw")

SCHEMA = """{
  "in_short": "1-2 sentences: what it is and my verdict",
  "key_points": ["3-6 bullets, hard facts: numbers, versions, prices, licence, who is behind it"],
  "details": "1-3 short paragraphs, 80-200 words (videos up to 300)",
  "ideas": [{"project": "%(projects)s", "fit": "direct|conditional",
             "idea": "one concrete change, naming the service or stage it touches",
             "missing": "only for conditional: the one condition that is not met"}],
  "no_fit_reason": "only when ideas is empty: one clause with what is missing",
  "project_links": [1, 4]
}"""

PROJECT_LINE = (
    "PROJECT LINE: every item needs one. A direct fit goes in ideas with the service or stage "
    "it would change (karakeep, pihole, arr-box, paperclip, the k3s cluster, hindsight, the "
    "image studio, the tester stage). A conditional fit is the same idea with fit set to "
    "conditional and the one missing condition in missing. When there is no fit and the item "
    "is server, CLI, agent or model software, put the missing piece in no_fit_reason as one "
    "clause. A bare \"Nothing for my projects\" is only for items that are not software I could "
    "run. Never invent a service or a fit, and never name a project that is not in the list."
)


MATCH_SCHEMA = """{
  "candidates": ["up to 3 names from the list whose job this thing would do"],
  "fit": "direct | conditional | none",
  "project": "<one of: %(projects)s>",
  "idea": "one concrete change, naming the service or stage it would touch",
  "missing": "only for conditional: the one condition that is not met",
  "no_fit_reason": "only for none: one clause naming the job and why it does not land",
  "spark": {"project": "<one of: %(projects)s>", "idea": "one new thing to build from this item, or leave spark out"}
}"""


PROJECT_LINK_RULE = {
    "riffradar": "riffradar",
    "homelab-2nd": "homelab-2nd",
    "ideogram4-local": "ideogram4-local",
}


def log(msg: str) -> None:
    print(f"[{datetime.now(TZ):%H:%M:%S}] {msg}", flush=True)


def yesterday() -> str:
    return (datetime.now(TZ).date() - timedelta(days=1)).isoformat()


class Reporter:
    """report.json, rewritten after every item so a poller can watch it."""

    def __init__(self, path: Path, meta: dict):
        self.path = path
        self.lock = threading.Lock()
        self.data = dict(meta, started=datetime.now(TZ).isoformat(), items=[], counts={})

    def update(self, **kw) -> None:
        with self.lock:
            self.data.update(kw)
            self._write()

    def add_item(self, row: dict) -> None:
        with self.lock:
            kept = [r for r in self.data["items"] if r.get("id") != row.get("id")]
            self.data["items"] = kept + [row]
            self._write()

    def _write(self) -> None:
        tmp = self.path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.data, indent=2, ensure_ascii=False))
        tmp.replace(self.path)


def read_prompt(name: str) -> str:
    return (PROMPTS / name).read_text().strip()


# ------------------------------------------------------------------ inputs
def ensure_inputs(day: str, cfg: dict, rundir: Path, resume: bool) -> tuple[dict, dict]:
    """Manifest + enrichment. Reuses existing files; runs the ported stages when missing."""
    vault = expand(cfg["paths"]["vault_root"])
    daydir = vault / "karakeep" / day
    manifest_p = daydir / "manifest.json"
    enriched_p = daydir / "enriched.json"
    if not manifest_p.exists() or (resume and not manifest_p.exists()):
        log("fetch: running the ported Karakeep processor")
        env = dict(os.environ)
        out = subprocess.run(
            [sys.executable, str(HERE / "plumbing" / "kk.py"), "--date", day],
            capture_output=True, text=True, env=env,
        )
        log(f"fetch: exit {out.returncode} {(out.stderr or '').strip()[:300]}")
    if not enriched_p.exists():
        log("enrich: running the ported enrichment stage")
        out = subprocess.run(
            [sys.executable, str(HERE / "plumbing" / "enrich.py"), "--date", day],
            capture_output=True, text=True, env=dict(os.environ),
        )
        log(f"enrich: exit {out.returncode} {(out.stderr or '').strip()[:300]}")
    if not manifest_p.exists():
        raise ConfigError(f"no manifest for {day}: {manifest_p} does not exist")
    manifest = json.loads(manifest_p.read_text())
    enriched = json.loads(enriched_p.read_text()) if enriched_p.exists() else {"bookmarks": []}
    return manifest, enriched


def merge_items(manifest: dict, enriched: dict) -> list[dict]:
    """Enrichment wins for display fields; the manifest wins for the item set and order."""
    by_id = {b.get("id"): b for b in enriched.get("bookmarks", [])}
    out = []
    for b in manifest.get("bookmarks", []):
        merged = dict(by_id.get(b["id"], {}))
        merged.update({k: v for k, v in b.items() if v not in (None, "", [])})
        out.append(merged)
    return out


# ------------------------------------------------------------------ writer
def build_prompt(day: str, n: int, total: int, it: dict, text: str, cands: list[dict],
                 projects: str, roundup: bool, allowed: list[str]) -> str:
    label = it.get("channel") or it.get("publisher") or "unknown"
    bits = [
        f"DAY: {day}",
        f"ITEM {n} of {total}",
        f"TITLE: {it.get('real_title') or it.get('title') or ''}",
        f"SOURCE: {label}",
        f"URL: {it.get('url') or ''}",
        f"KARAKEEP ID: {it.get('id') or ''}",
        f"TYPE: {'video' if it.get('video_id') else 'article'}",
        f"ROUNDUP: {'yes' if roundup else 'no'}",
        "",
        "MY PROJECTS (use these to decide the ideas, nothing else):",
        projects,
        "",
        "CANDIDATE LINKS (answer with these numbers only, never a URL):",
        linklib.format_candidates(cands) or "(none)",
        "",
        "SOURCE TEXT:",
        text or "(no text could be fetched: write what the title and the candidate links support, and say plainly that the body was not available)",
        "",
        "Reply with JSON only, exactly this shape:",
        SCHEMA % {"projects": "|".join(allowed)},
        "",
        PROJECT_LINE,
    ]
    if roundup:
        bits.append(
            '\nThis is a roundup. Add "projects": ["Name", "Name", ...] with every project '
            "the source text actually names (2 to 14 names). Do not invent names."
        )
    return "\n".join(bits)


def build_match_prompt(day: str, n: int, it: dict, data: dict, projects: str,
                       inventory: str, allowed: list[str]) -> str:
    written = " ".join([
        str(data.get("in_short") or ""),
        " ".join(str(p) for p in (data.get("key_points") or [])),
        str(data.get("details") or ""),
    ])
    return "\n".join([
        f"DAY: {day}",
        f"ITEM {n}",
        f"TITLE: {it.get('real_title') or it.get('title') or ''}",
        f"SOURCE: {it.get('channel') or it.get('publisher') or 'unknown'}",
        f"URL: {it.get('url') or ''}",
        "",
        "MY PROJECTS:",
        projects,
        "",
        "MY INVENTORY: repos, boards and services I already have. Use these names, never invent one:",
        inventory,
        "",
        "THE ITEM, already written. Do not rewrite it. Use it for context only:",
        written[:2500],
        "",
        "Decide the project line and, when it earns one, a spark. Work in this order. First list "
        "in candidates up to three names from my projects whose job this thing would do. Is it "
        "software I could run, as a server app, CLI, library, agent tool or model? If not, "
        "candidates is empty and you answer none. If a candidate exists, the answer is a fit: "
        "choose the closest one, put the concrete change in idea, and put any doubt in missing "
        "with fit set to conditional. Only when candidates is empty does it become none, and "
        "then no_fit_reason names the job and says why it does not land. Never invent a service.",
        "",
        "Then, separately, decide whether this item sparks something I could build. A spark "
        "connects the item to a repo, a board or a service from the inventory, even loosely, "
        "and points at a new thing rather than at a job I already have. Start it from the "
        "concrete name it borrows: \"DeChord could recognise the chords in a practice "
        "recording and RiffRadar could log the key and progression\" is a spark. Prefer my own "
        "repos and boards (DeChord, zwhisper, setlistrs, vrr-departure-board, Osiris, "
        "OpenPharaoh, Riff Radar, Star Office, Image Studio, honcho) over the homelab services, "
        "which already get the fit lines. It may be impractical. It must use real names from "
        "the inventory. Most items do not earn one, so only answer a spark when the connection "
        "would make me want to build it. A spark never replaces the fit line, and an item can "
        "have both or neither.",
        "",
        "Reply with JSON only, exactly this shape:",
        MATCH_SCHEMA % {"projects": "|".join(allowed)},
    ])


def apply_project_pass(writer: Writer, system: str, day: str, n: int, it: dict, data: dict,
                       cands: list[dict], projects: str, inventory: str, allowed: list[str],
                       components: dict[str, list[str]], max_tokens: int) -> dict:
    """A second, narrow writer call whose only job is the project line and the spark."""
    ask = build_match_prompt(day, n, it, data, projects, inventory, allowed)
    reply = writer.call(system, ask, max_tokens=max_tokens)
    got = extract_json(reply)
    if not isinstance(got, dict):
        return data
    fit = str(got.get("fit") or "").strip().lower()
    out = dict(data)
    if fit == "none":
        reason = got.get("no_fit_reason")
        out["ideas"] = []
        if isinstance(reason, str) and reason.strip():
            out["no_fit_reason"] = reason
        else:
            out.pop("no_fit_reason", None)
    elif fit in ("direct", "conditional"):
        idea = {"project": got.get("project"), "idea": got.get("idea"), "fit": fit}
        if fit == "conditional":
            idea["missing"] = got.get("missing")
        out["ideas"] = [idea]
        out.pop("no_fit_reason", None)
    else:
        return data
    spark = got.get("spark")
    if isinstance(spark, dict) and spark.get("idea"):
        out["spark"] = {"project": spark.get("project"), "idea": spark.get("idea")}
    errors = itemlib.validate(out, max(1, len(cands)), allowed, bool(it.get("video_id")),
                              False, components)
    if errors:
        log(f"project pass rejected for item {n}: {'; '.join(errors)[:160]}")
        return data
    lint = itemlib.lint(itemlib.render_probe(out, allowed))
    if lint:
        log(f"project pass failed the voice lint for item {n}: {'; '.join(lint)[:160]}")
        return data
    return out


def write_item(writer: Writer, system: str, prompt: str, cands: list[dict],
               allowed: list[str], is_video: bool, roundup: bool,
               banned: list[str], max_tokens: int = 2000,
               components: dict[str, list[str]] | None = None) -> tuple[dict | None, list[str], int]:
    """One writer call, one retry with the errors attached. Returns (item, errors, tries)."""
    errors: list[str] = []
    reply = ""
    for attempt in range(2):
        ask = prompt if attempt == 0 else (
            prompt
            + "\n\nYour previous answer was rejected. Fix exactly these problems and reply "
              "with the corrected JSON only:\n- " + "\n- ".join(errors)
        )
        reply = writer.call(system, ask, max_tokens=max_tokens)
        try:
            data = extract_json(reply)
        except ModelError as exc:
            errors = [f"the reply was not valid JSON: {exc}"]
            continue
        errors = itemlib.validate(data, len(cands), allowed, is_video, roundup, components)
        if not errors:
            rendered = itemlib.render_probe(data, allowed)
            lint = itemlib.lint(rendered, banned)
            if lint:
                errors = lint
                continue
            return data, [], attempt + 1
    return None, errors or ["unknown failure"], 2


def resolve_roundup(day: str, n: int, it: dict, names: list[str],
                    rundir: Path) -> list[dict]:
    """Project links for a roundup: resolved and probed by the ported resolver."""
    payload = [{"n": n, "names": names, "source": it.get("url") or ""}]
    inp = rundir / f"roundup_{n}.in.json"
    outp = rundir / f"roundup_{n}.links.json"
    md = rundir / f"roundup_{n}.blocks.md"
    inp.write_text(json.dumps(payload, indent=2))
    cmd = [sys.executable, str(HERE / "plumbing" / "roundup_links.py"), str(inp),
           "--out", str(outp), "--md", str(md)]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        log(f"roundup {n}: resolver exit {out.returncode} ({(out.stdout or '').strip()[-160:]})")
    except subprocess.TimeoutExpired:
        log(f"roundup {n}: resolver timed out, shipping without project links")
        return []
    rows: list[dict] = []
    if outp.exists():
        try:
            data = json.loads(outp.read_text())
        except json.JSONDecodeError:
            data = {}
        rows = parse_roundup_rows(data, n)
    return rows


def parse_roundup_rows(data: object, n: int) -> list[dict]:
    """Read the resolver's links.json into render rows: name, url, what.

    The resolver writes {"results": {"<n>": [row, ...]}, "blocks": ..., ...}; older
    shapes nested the rows under "projects"/"links". Flat rows are accepted too.
    """
    if isinstance(data, dict):
        results = data.get("results")
        if isinstance(results, dict):
            data = results.get(str(n)) or []
        else:
            data = data.get("roundups") or data.get("items") or []
    rows: list[dict] = []
    for entry in data if isinstance(data, list) else []:
        if not isinstance(entry, dict):
            continue
        nested = entry.get("projects") or entry.get("links")
        for row in nested if isinstance(nested, list) else [entry]:
            if isinstance(row, dict) and (row.get("url") or row.get("final")):
                rows.append({"name": row.get("name") or row.get("project") or "",
                             "url": row.get("url") or row["final"],
                             "what": row.get("what") or row.get("blurb") or ""})
    return rows


# ------------------------------------------------------------------ budget and safety
def model_limits(cfg: dict, model: str) -> dict:
    """The writer budget for this model: input window and answer ceiling.

    `[writer.limits.default]` first, then an optional `[writer.limits."<model>"]`
    override. The window exists because Cloudflare cuts a call at 100 s: a model that
    thinks for a minute before it writes cannot also chew a 26k-character transcript
    (see README, "The 100 s edge").

    An `extra_body` table in the same block is passed through to the request unchanged
    (a provider knob such as `reasoning_effort`); it is the one non-numeric member.
    """
    writer_cfg = cfg.get("writer") or {}
    limits = writer_cfg.get("limits") or {}
    out = {
        "max_tokens": int(writer_cfg.get("max_tokens", 2000)),
        "article_chars": int(cfg["limits"]["article_chars"]),
        "transcript_chars": int(cfg["limits"]["transcript_chars"]),
    }
    out.update(limits.get("default") or {})
    out.update(limits.get(model) or {})
    raw_extra = out.pop("extra_body", None)
    nums: dict[str, object] = {k: int(v) for k, v in out.items()}
    nums["extra_body"] = dict(raw_extra) if isinstance(raw_extra, dict) else {}
    return nums


def clip(text: str, limit: int) -> str:
    """Head plus tail: the intro and the conclusion of a long transcript both matter."""
    if limit <= 0 or len(text) <= limit:
        return text
    head = int(limit * 0.7)
    tail = limit - head
    return f"{text[:head]}\n[... middle of the source omitted ...]\n{text[-tail:]}"


def guard_item(it: dict, process, record) -> None:
    """Run one item's writer pass; any exception becomes a visible dropped row.

    A worker that raised used to kill its thread and take its item with it: the item
    landed in neither `report.json.items` nor `report.json.dropped`, so the counts, the
    drop ratio and the intro line all undercounted. Nothing leaves this function
    unrecorded.
    """
    row: dict = {"id": it.get("id"), "title": (it.get("title") or "")[:90]}
    try:
        row.update(process())
    except Exception as exc:  # noqa: BLE001 - one item must never take the run down
        row.update(status="dropped",
                   errors=[f"worker crashed: {type(exc).__name__}: {exc}"])
    try:
        record(row)
    except Exception as exc:  # noqa: BLE001 - the report write itself is the last resort
        log(f"REPORT FAILED for {row.get('id')}: {type(exc).__name__}: {exc}")


# ------------------------------------------------------------------ main
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Morning Brew builder")
    ap.add_argument("--date", default=None, help="YYYY-MM-DD (default: yesterday, Europe/Warsaw)")
    ap.add_argument("--resume", action="store_true", help="only redo missing or failed items")
    ap.add_argument("--dry-run", action="store_true",
                    help="build and check into a temp dir: no vault write, no commit, no push")
    ap.add_argument("--model", default=None, help="override the writer model from config.toml")
    ap.add_argument("--limit", type=int, default=0, help="only the first N items (smoke tests)")
    args = ap.parse_args(argv)

    started = time.time()
    cfg = load_config()
    day = args.date or yesterday()
    try:
        datetime.strptime(day, "%Y-%m-%d")
    except ValueError:
        log(f"--date must be YYYY-MM-DD, got {day!r}")
        return 2

    try:
        api_key = require_env(cfg["writer"]["api_key_env"],
                              "It is the key for llm.voitech.dev.")
        kk_key = require_env(cfg["karakeep"]["api_key_env"],
                             "It is the Karakeep API key the fetch stage needs.")
        kk_server = require_env(cfg["karakeep"]["server_env"],
                                "It is the Karakeep server address, https://keep.voitech.dev.")
    except ConfigError as exc:
        log(f"config: {exc}")
        return 2

    vault = expand(cfg["paths"]["vault_root"])
    blog = expand(cfg["paths"]["blog_repo"])
    rundir = Path(tempfile.mkdtemp(prefix=f"brew-{day}-")) if args.dry_run else (
        Path(os.environ.get("TMPDIR", "/tmp")) / f"brew-{day}")
    rundir.mkdir(parents=True, exist_ok=True)
    model = args.model or cfg["writer"]["model"]

    reporter = Reporter(rundir / "report.json", {
        "date": day, "model": model, "dry_run": args.dry_run, "run_dir": str(rundir),
    })

    log(f"Morning Brew {day}: model {model}, run dir {rundir}")
    manifest, enriched = ensure_inputs(day, cfg, rundir, args.resume)
    items = merge_items(manifest, enriched)
    if args.limit:
        items = items[: args.limit]
    total = len(items)
    log(f"{total} items to write")

    system = "\n\n".join([read_prompt("voice-card.md"), read_prompt("digest-rules.md")])
    projects = read_prompt("projects.md")
    inventory = read_prompt("inventory.md") if (PROMPTS / "inventory.md").exists() else ""
    banned = itemlib.load_banned()
    allowed = list(cfg["projects"]["allowed"])
    components = cfg["projects"].get("components") or {}
    project_pass = bool(cfg["writer"].get("project_pass", False))
    limits = model_limits(cfg, model)
    writer = Writer(model, cfg["writer"]["base_url"], api_key,
                    timeout=int(cfg["writer"].get("timeout_sec", 0)) or None,
                    extra=limits.get("extra_body"))

    a_chars = limits["article_chars"]
    t_chars = limits["transcript_chars"]
    done: dict[int, dict] = {}
    dropped: list[dict] = []
    n_ok = n_retried = 0
    lock = threading.Lock()

    def record(row: dict) -> None:
        nonlocal n_ok, n_retried
        with lock:
            if row.get("status") == "dropped":
                dropped.append(row)
            elif int(row.get("tries", 1)) > 1:
                n_retried += 1
            else:
                n_ok += 1
            reporter.add_item(row)
        if row.get("status") == "dropped":
            log(f"DROP {row.get('title')}: {'; '.join(row.get('errors') or [])[:200]}")

    def work(idx: int, it: dict) -> None:
        def process() -> dict:
            is_video = bool(it.get("video_id"))
            roundup = linklib.is_roundup_title(it.get("real_title") or it.get("title") or "")
            text = linklib.transcript_text(it, vault) if is_video else ""
            src = "transcript"
            if not text:
                text, src = linklib.article_text(it, cfg, kk_key, kk_server)
            text = clip(text, t_chars if is_video else a_chars)
            cands = linklib.candidates(it, text)
            prompt = build_prompt(day, idx + 1, total, it, text, cands, projects, roundup,
                                  allowed)
            row = {"id": it.get("id"), "title": (it.get("title") or "")[:90],
                   "text_source": src, "candidates": len(cands)}
            try:
                data, errors, tries = write_item(writer, system, prompt, cands, allowed,
                                                 is_video, roundup, banned,
                                                 limits["max_tokens"], components)
            except ModelError as exc:
                data, errors, tries = None, [str(exc)], 1
            if data is None:
                row.update(status="dropped", errors=errors)
                return row
            if project_pass:
                try:
                    data = apply_project_pass(writer, system, day, idx + 1, it, data, cands,
                                              projects, inventory, allowed, components,
                                              min(6000, limits["max_tokens"]))
                except ModelError as exc:
                    log(f"project pass failed for item {idx + 1}: {exc}")
            row.update(status="retried" if tries > 1 else "ok", errors=[], tries=tries)
            done[idx] = {"item": data, "meta": it, "links": cands, "roundup": roundup}
            return row

        guard_item(it, process, record)

    workers = max(1, int(cfg["writer"]["parallel"]))
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        futures = [pool.submit(work, i, it) for i, it in enumerate(items)]
        for f in concurrent.futures.as_completed(futures):
            exc = f.exception()
            if exc:  # guard_item swallows the item-level ones; this is the last line
                log(f"worker crashed outside guard_item: {exc}")

    if not done:
        log("nothing came back from the writer, stopping")
        reporter.update(finished=datetime.now(TZ).isoformat(), counts={
            "ok": 0, "retried": 0, "dropped": len(dropped)})
        return 1

    # Roundup project links: resolved by the script, never by the model.
    for idx in sorted(done):
        entry = done[idx]
        if not entry["roundup"]:
            continue
        names = entry["item"].get("projects") or []
        entry["resolved"] = resolve_roundup(day, idx + 1, entry["meta"], names, rundir)

    groups: dict[str, list[str]] = {"Hand-bookmarked": [], "RSS": []}
    number = 0
    for idx in sorted(done):
        entry = done[idx]
        number += 1
        meta = {
            "title": entry["meta"].get("real_title") or entry["meta"].get("title") or "Untitled",
            "source": entry["meta"].get("channel") or entry["meta"].get("publisher") or "unknown",
            "url": entry["meta"].get("url") or "",
            "id": entry["meta"].get("id") or "",
            "image": entry["meta"].get("imageUrl") or entry["meta"].get("thumbnail") or "",
        }
        block = itemlib.render(number, entry["item"], meta, entry["links"],
                               entry.get("resolved"))
        src = (entry["meta"].get("source") or "").lower()
        key = "Hand-bookmarked" if src in ("hoard", "manual", "web") else "RSS"
        groups[key].append(block)

    body_parts: list[str] = []
    body = ""
    for name, blocks in groups.items():
        if not blocks:
            continue
        body_parts.append(f"### {name}\n")
        body_parts.extend(blocks)
    body = "\n".join(body_parts)
    if not body.strip():
        log("no items rendered, nothing to publish")
        return 1

    tags = []
    raw_tags = [t for it in items for t in (it.get("tags") or [])]
    for t in raw_tags:
        if t not in tags:
            tags.append(t)
    # The tag budget is not decided here: plumbing/tags.py owns the policy (a tag earns a
    # page only when >= 2 posts use it, max 14 per post). The raw union used to be cut at
    # 14 and every day's one-off tags grew the corpus vocabulary past the gate's budget
    # (GUL-2983). Exclude today's own post so its tags don't inflate their own count.
    freq, _ = taglib.corpus_freq(blog / "content", exclude=f"{day}-morning-brew.md")
    tags = taglib.cap_tags(tags, freq)

    intro_items = len(done)
    intro = (
        f"Morning Brew for {day}: {intro_items} items written from {total} hoarded bookmarks "
        f"and feeds, {len(dropped)} dropped after a failed retry."
    )
    post = publish.build_post(day, intro, body, tags)
    vnote = publish.build_vault_note(day, intro, body)

    if args.dry_run:
        out_post = rundir / f"{day}-morning-brew.md"
        out_note = rundir / f"{day}.md"
    else:
        out_post = blog / "content" / f"{day}-morning-brew.md"
        out_note = vault / "karakeep" / day / f"{day}.md"
    publish.write(out_post, post)
    publish.write(out_note, vnote)
    log(f"wrote {out_post}")

    gate_cmd = [sys.executable, str(HERE / "gate.py"), day,
                "--post", str(out_post), "--note", str(out_note)]
    gate_cmd.append("--dry-run" if args.dry_run else "--pre-push")
    gate = subprocess.run(gate_cmd, capture_output=True, text=True,
                          env={**os.environ, "MB_VAULT_ROOT": str(vault),
                               "MB_BLOG_REPO": str(blog)})
    log(gate.stdout.strip() or gate.stderr.strip()[:400])

    pushed, push_detail = publish.git_publish(
        blog, f"content/{day}-morning-brew.md",
        f"Morning Brew {day}: {intro_items} items, {len(dropped)} dropped", args.dry_run)
    live_url = f"{cfg['live']['base'].rstrip('/')}/{day}-morning-brew.html"
    live = None
    if pushed and not args.dry_run:
        ok, detail = publish.live_check(live_url)
        live = detail
        log(f"live check: {detail}")

    wall = round(time.time() - started, 1)
    counts = {"ok": n_ok, "retried": n_retried, "dropped": len(dropped), "items": intro_items}
    reporter.update(finished=datetime.now(TZ).isoformat(), wall_sec=wall, counts=counts,
                    dropped=dropped, post=str(out_post), live_url=live_url, live=live,
                    pushed=pushed, push_detail=push_detail)

    ratio = len(dropped) / max(1, total)
    ok = gate.returncode == 0 and pushed and ratio <= float(cfg["limits"]["max_drop_ratio"])
    log(f"done in {wall}s: {counts} gate={'pass' if gate.returncode == 0 else 'fail'} "
        f"dropped={ratio:.1%}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
