# HAND-WRITTEN: not modified by `uv run poe generate`. Edit directly.
"""Tests for scripts/generation/follow_up.py.

Surfaces are built directly and poe is stubbed, so no step really runs.
"""

from __future__ import annotations

import pytest

from scripts.generation import follow_up

_BEFORE = {
    "schema_version": 1,
    "requirements": {},
    "gencode": {},
    "services": {
        "kmeta": {
            "mounted": True,
            "operations": {},
            "models": [],
            "fields": {
                "Config": {"vaultId": {"type": "Optional[str]", "required": False}}
            },
            "enums": {},
        }
    },
}
_AFTER = {
    **_BEFORE,
    "services": {"kmeta": {**_BEFORE["services"]["kmeta"], "fields": {"Config": {}}}},
}

_CHANGELOG = "# Changelog\n\n## Unreleased\n\nIntro.\n\n## 1.0.0\n\nOld.\n"


@pytest.fixture
def changelog(tmp_path, monkeypatch):
    path = tmp_path / "CHANGELOG.md"
    path.write_text(_CHANGELOG, encoding="utf-8")
    monkeypatch.setattr(follow_up, "CHANGELOG", path)
    monkeypatch.setattr(follow_up, "LOG_DIR", tmp_path / "logs")
    monkeypatch.setattr(follow_up, "PROJECT_ROOT", tmp_path)
    return path


@pytest.fixture
def steps(monkeypatch):
    """Records each step run, and fails the ones named in `.failing`."""
    ran: list[str] = []
    failing: set[str] = set()
    monkeypatch.setattr(
        follow_up,
        "_run_step",
        lambda name, task: ran.append(name) or name not in failing,
    )
    ran_steps = type("Steps", (), {"ran": ran, "failing": failing})
    return ran_steps


def test_block_goes_at_the_top_of_unreleased(changelog):
    delta = follow_up.api_surface.diff(_BEFORE, _AFTER)

    follow_up.write_changelog_block(delta, changelog)

    text = changelog.read_text(encoding="utf-8")
    assert text.index("## Unreleased") < text.index("kentik-gen:surface-changes")
    assert text.index("/kentik-gen:surface-changes") < text.index("Intro.")
    assert "`Config.vaultId`" in text


def test_block_is_replaced_not_duplicated(changelog):
    delta = follow_up.api_surface.diff(_BEFORE, _AFTER)

    follow_up.write_changelog_block(delta, changelog)
    follow_up.write_changelog_block(delta, changelog)

    assert (
        changelog.read_text(encoding="utf-8").count(
            "<!-- kentik-gen:surface-changes -->"
        )
        == 1
    )


def test_missing_unreleased_section_raises(tmp_path):
    path = tmp_path / "CHANGELOG.md"
    path.write_text("# Changelog\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Unreleased"):
        follow_up.write_changelog_block(
            follow_up.api_surface.diff(_BEFORE, _AFTER), path
        )


def test_nothing_runs_when_the_surface_is_unchanged(changelog, steps):
    assert follow_up.run(_BEFORE, _BEFORE)

    assert steps.ran == []
    assert changelog.read_text(encoding="utf-8") == _CHANGELOG


def test_nothing_runs_without_a_committed_record(changelog, steps):
    assert follow_up.run(None, _AFTER)

    assert steps.ran == []


def test_every_step_runs_in_order_when_the_surface_changed(changelog, steps):
    assert follow_up.run(_BEFORE, _AFTER)

    assert steps.ran == [
        "lint",
        "check-changelog",
        "docs-build",
        "test",
        "typecheck",
        "impact-report",
    ]
    assert "kentik-gen:surface-changes" in changelog.read_text(encoding="utf-8")


def test_a_failed_step_does_not_stop_the_rest_and_fails_the_run(
    changelog, steps, capsys
):
    steps.failing.add("test")

    assert not follow_up.run(_BEFORE, _AFTER)

    assert steps.ran[-1] == "impact-report"
    assert "Follow-up failed: test" in capsys.readouterr().out
