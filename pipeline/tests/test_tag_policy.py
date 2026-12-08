"""The tag policy: corpus-frequency filter first, then the per-post cap (GUL-2983)."""

from __future__ import annotations

from pathlib import Path

import pytest

from plumbing import tags as taglib

PIPELINE = Path(__file__).resolve().parent.parent


def write_post(content: Path, name: str, tags: list[str]) -> None:
    (content / name).write_text(
        "---\ntitle: x\ntags: " + ", ".join(tags) + "\n---\n\n## 1. item\n\nbody\n",
        encoding="utf-8",
    )


@pytest.fixture()
def corpus(tmp_path: Path) -> Path:
    """Three posts: `linux` and `common` on two of them, `oneoff` on one."""
    content = tmp_path / "content"
    content.mkdir()
    write_post(content, "2026-12-05-morning-brew.md", ["linux", "python", "common"])
    write_post(content, "2026-12-06-morning-brew.md", ["linux", "common"])
    write_post(content, "2026-12-07-morning-brew.md", ["linux", "common", "oneoff"])
    return content


def test_frequency_counts_posts_not_occurrences(corpus: Path) -> None:
    freq, posts = taglib.corpus_freq(corpus, exclude="2026-12-07-morning-brew.md")
    assert posts == 2
    assert freq["linux"] == 2 and freq["common"] == 2
    assert freq["python"] == 1


def test_two_post_tag_survives_a_one_off_is_dropped(corpus: Path) -> None:
    freq, _ = taglib.corpus_freq(corpus, exclude="2026-12-07-morning-brew.md")
    assert taglib.cap_tags(["linux", "oneoff", "common"], freq) == ["linux", "common"]


def test_order_is_kept(corpus: Path) -> None:
    freq, _ = taglib.corpus_freq(corpus, exclude="2026-12-07-morning-brew.md")
    assert taglib.cap_tags(["common", "linux"], freq) == ["common", "linux"]


def test_at_most_fourteen_tags(corpus: Path) -> None:
    freq, _ = taglib.corpus_freq(corpus)
    many = [f"t{i}" for i in range(20)]
    freq.update({t: 2 for t in many})
    kept = taglib.cap_tags(many, freq)
    assert len(kept) == taglib.MAX_TAGS == 14
    assert kept[:2] == ["t0", "t1"]


def test_brew_uses_the_shared_policy() -> None:
    """No second copy of the policy in brew.py: it must call tags.py."""
    src = (PIPELINE / "brew.py").read_text(encoding="utf-8")
    assert "taglib.cap_tags(tags, freq)" in src
    assert "tags = tags[:14]" not in src
