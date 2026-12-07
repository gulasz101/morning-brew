"""Tests for the gate's tag guard (check 7).

The guard must catch tag sprawl per edition and must never be permanently red:
the corpus only grows, so a fixed global ceiling fails forever once crossed.
"""

from __future__ import annotations

from pathlib import Path

from gate import (
    MAX_NEW_TAGS_PER_EDITION,
    MAX_TAGS_CORPUS_SOFT,
    MAX_TAGS_PER_POST,
    tag_budget,
)


def _post(path: Path, tags: list[str]) -> None:
    path.write_text(
        "---\ntitle: t\ntags: " + ", ".join(tags) + "\n---\n\nbody\n", encoding="utf-8"
    )


def test_reusing_vocabulary_passes(tmp_path: Path) -> None:
    _post(tmp_path / "2026-01-01-morning-brew.md", ["Linux", "Python"])
    _post(tmp_path / "2026-01-02-morning-brew.md", ["Linux", "Rust"])

    problems, warnings, stats = tag_budget(
        ["Linux", "Rust"], tmp_path, "2026-01-02-morning-brew.md"
    )

    assert problems == []
    assert warnings == []
    assert stats["new"] == 1
    assert stats["corpus"] == 3


def test_whole_corpus_is_old_vocabulary_passes_with_big_corpus(tmp_path: Path) -> None:
    # 1000 existing tags: a fixed ceiling of 600 would fail here forever. The
    # growth guard must not care, as long as today's tags are not brand new.
    old = [f"Topic {i}" for i in range(MAX_TAGS_CORPUS_SOFT)]
    for i in range(0, len(old), MAX_TAGS_PER_POST):
        _post(tmp_path / f"2025-01-{i // MAX_TAGS_PER_POST:02d}-morning-brew.md", old[i : i + MAX_TAGS_PER_POST])

    problems, warnings, _ = tag_budget(old[:MAX_TAGS_PER_POST], tmp_path, "today.md")

    assert problems == []
    assert not any("soft ceiling" in w for w in warnings)


def test_corpus_ceiling_only_warns(tmp_path: Path) -> None:
    old = [f"Topic {i}" for i in range(MAX_TAGS_CORPUS_SOFT + 5)]
    for i in range(0, len(old), MAX_TAGS_PER_POST):
        _post(tmp_path / f"2025-02-{i // MAX_TAGS_PER_POST:02d}-morning-brew.md", old[i : i + MAX_TAGS_PER_POST])

    problems, warnings, _ = tag_budget(old[:MAX_TAGS_PER_POST], tmp_path, "today.md")

    assert problems == []
    assert any("soft ceiling" in w for w in warnings)


def test_too_many_new_tags_fails(tmp_path: Path) -> None:
    _post(tmp_path / "2026-01-01-morning-brew.md", ["Linux"])
    # One more than the budget, and nothing reused.
    tags = [f"Brand New {i}" for i in range(MAX_NEW_TAGS_PER_EDITION + 1)]

    problems, _, stats = tag_budget(tags, tmp_path, "2026-01-02-morning-brew.md")

    assert len(problems) == 1
    assert "brand-new tags" in problems[0]
    assert stats["new"] == MAX_NEW_TAGS_PER_EDITION + 1


def test_new_tags_at_the_budget_warns_not_fails(tmp_path: Path) -> None:
    _post(tmp_path / "2026-01-01-morning-brew.md", ["Linux"])
    tags = [f"Brand New {i}" for i in range(MAX_NEW_TAGS_PER_EDITION)]

    problems, warnings, _ = tag_budget(tags, tmp_path, "2026-01-02-morning-brew.md")

    assert problems == []
    assert any("at the" in w for w in warnings)


def test_too_many_tags_on_the_post_still_fails(tmp_path: Path) -> None:
    tags = [f"Topic {i}" for i in range(MAX_TAGS_PER_POST + 1)]

    problems, _, _ = tag_budget(tags, tmp_path, "post.md")

    assert any("tags on the post" in p for p in problems)


def test_own_post_is_excluded_from_the_corpus(tmp_path: Path) -> None:
    today = tmp_path / "2026-01-02-morning-brew.md"
    _post(today, ["Solo Topic"])
    _post(tmp_path / "2026-01-01-morning-brew.md", ["Linux"])

    _, _, stats = tag_budget(["Solo Topic", "Linux"], tmp_path, today.name)

    # Its own tag must not count as established vocabulary for itself.
    assert stats["new"] == 1
    assert stats["corpus"] == 2
