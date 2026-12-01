"""Method identity checks only. No game is generated or played."""

import shutil
from pathlib import Path

import pytest

from ai_game_bench import submissions as s

ROOT = Path(__file__).resolve().parents[1]
METHOD = "box-push-browser-pilot-v1"


def test_box_push_method_is_pinned_and_not_executable():
    policy, _sha, _prompt = s.load_policy(ROOT, METHOD)
    assert policy.task.kind == "browser_protocol"
    assert sum(c.weight for c in policy.criteria) == 100
    assert len(policy.criteria) == 15
    assert not (ROOT / "datasets" / METHOD).exists()


@pytest.mark.parametrize("filename", ["instruction.md", "rubric.json", "evaluation.md"])
def test_box_push_edits_break_the_frozen_identity(tmp_path, filename):
    shutil.copytree(ROOT / "policies", tmp_path / "policies")
    shutil.copytree(ROOT / "protocols", tmp_path / "protocols")
    (tmp_path / "protocols" / METHOD / filename).write_text("changed")
    with pytest.raises(s.InvalidSubmission, match="Frozen task bytes"):
        s.load_policy(tmp_path, METHOD)
