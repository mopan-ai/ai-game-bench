"""Method identity and synthetic export tests only. No game is generated or played."""

from __future__ import annotations

import json
import shutil
import socket
import tomllib
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from ai_game_bench import cli
from ai_game_bench import submissions as s

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/submissions/synthetic-counter"
METHOD = "tower-defense-browser-pilot-v1"
UX = {"readability", "guidance", "feedback", "presentation"}


@pytest.fixture(autouse=True)
def offline_only(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("Method/export tests must not connect to a platform or model")

    monkeypatch.setattr(socket, "create_connection", forbidden)
    monkeypatch.setattr(socket, "getaddrinfo", forbidden)
    monkeypatch.setattr(socket.socket, "connect", forbidden)


def recalculate(record, policy):
    result = record["attempts"][0]["result"]
    scores = {v["criterion_id"]: v["score"] for v in result["criteria"]}
    if any(score is None for score in scores.values()):
        result["total"] = None
        return
    result["total"] = round(sum(c.weight * scores[c.id] / 10 for c in policy.criteria), 6)


def save(package: Path, record: dict):
    (package / "manifest.json").write_bytes(s.encode(record))


def synthetic_v02_package(tmp_path: Path, seconds: int = 1950):
    """Invented v0.2 format/arithmetic fixture; never report as gameplay evidence."""
    policy, sha, prompt = s.load_policy(ROOT, METHOD)
    record = json.loads((EXAMPLE / "manifest.json").read_text())
    instructions = b"Hypothetical public evaluator instructions for format testing only.\n"
    record.update(
        schema_version="public-submission/0.2",
        id="synthetic-" + METHOD,
        policy_id=METHOD,
        policy_sha256=sha,
        source_kind="browser_observation",
        source_ref="synthetic-no-actual-game",
    )
    record["creator"]["platform"] = "synthetic-fixture"
    attempt = record["attempts"][0]
    attempt["artifact"].update(
        kind="public_url", url="https://example.com/synthetic-td", bundle_sha256=None
    )
    attempt["result"].update(
        mode="agent_visual",
        model="synthetic-evaluator",
        creation_context_hidden=False,
        configuration={
            "harness_version": "0.1.0",
            "effort": "medium",
            "instructions_file": "evaluator-instructions.md",
            "instructions_sha256": s.digest(instructions),
            "tools": [{"name": "browser-screenshot", "version": "0.1.0"}],
            "access_mode": "screenshot_only",
            "browser": "chromium",
            "browser_version": "130.0",
            "viewport_width": 1280,
            "viewport_height": 800,
            "clock": "realtime",
        },
    )
    time_score = round(10 * max(0, min(1, (3600 - seconds) / 3300)), 6)
    attempt["result"]["criteria"] = [
        {
            "criterion_id": c.id,
            "status": "passed" if score == 10 else "partial" if score else "failed",
            "score": score,
            "reason": "Invented arithmetic fixture, not a gameplay observation.",
            "evidence_events": ["e-observe"],
        }
        for c in policy.criteria
        for score in [time_score if c.id == "delivery-time" else 10]
    ]
    recalculate(record, policy)
    creation = [json.loads(line) for line in (EXAMPLE / "creation.jsonl").read_text().splitlines()]
    evaluation = [
        json.loads(line) for line in (EXAMPLE / "evaluation.jsonl").read_text().splitlines()
    ]
    start = datetime(2026, 1, 1, tzinfo=UTC)
    creation[0]["at"] = start.isoformat()
    creation[1].update(at=(start + timedelta(seconds=1)).isoformat(), prompt=prompt)
    creation[-1]["at"] = (start + timedelta(seconds=seconds + 1)).isoformat()
    for i, event in enumerate(evaluation):
        event["at"] = (start + timedelta(seconds=seconds + i + 2)).isoformat()
    package = tmp_path / f"{METHOD}-{seconds}"
    package.mkdir()
    blobs = {
        "creation.jsonl": b"\n".join(json.dumps(e).encode() for e in creation) + b"\n",
        "evaluation.jsonl": b"\n".join(json.dumps(e).encode() for e in evaluation) + b"\n",
        "evaluator-instructions.md": instructions,
        "observations.txt": b"Hypothetical format/arithmetic fixture. No game or browser was run.",
    }
    for name, data in blobs.items():
        (package / name).write_bytes(data)
    record["files"] = [
        {"path": name, "sha256": s.digest(data), "bytes": len(data)} for name, data in blobs.items()
    ]
    save(package, record)
    return package, record, policy


def test_tower_defense_method_is_pinned_platform_neutral_and_not_executable():
    policy, sha, prompt = s.load_policy(ROOT, METHOD)
    directory = ROOT / "protocols" / METHOD
    assert tomllib.loads((directory / "task.toml").read_text())["protocol"]["status"] == "proposed"
    assert policy.schema_version == "public-policy/0.2"
    assert policy.task.kind == "browser_protocol"
    assert policy.prompt_mode == "full_instruction"
    assert prompt == (directory / "instruction.md").read_text()
    assert all(name not in prompt.lower() for name in ("mopan", "gemini", "harbor", "rubric"))
    assert len(sha) == 64
    assert policy.attempt_limit == 1 and policy.timeout_seconds == 3600
    assert policy.allow_followups and not policy.allow_repairs
    assert policy.artifact_kinds == ["public_url"]
    assert len(policy.criteria) == 15
    assert all(c.max_score == 10 for c in policy.criteria)
    assert len([c for c in policy.criteria if not c.allow_partial]) == 10
    assert sum(c.weight for c in policy.criteria if not c.allow_partial) == 60
    assert sum(c.weight for c in policy.criteria if c.id in UX) == 10
    assert next(c.weight for c in policy.criteria if c.id == "delivery-time") == 30
    assert sum(c.weight for c in policy.criteria) == 100
    assert policy.time_score.full_credit_seconds == 300
    assert set(policy.time_score.required_passes) == {
        "ready",
        "placement",
        "wave-spawn",
        "combat-damage",
    }
    assert policy.measurement is not None
    assert len(policy.measurement.core_criteria) == 10
    assert not (ROOT / "datasets" / METHOD).exists()
    with pytest.raises(ValueError, match="existing directory"):
        cli.task_directory(ROOT, METHOD)


@pytest.mark.parametrize("filename", ["instruction.md", "rubric.json", "evaluation.md"])
def test_tower_defense_edits_break_the_frozen_identity(tmp_path, filename):
    shutil.copytree(ROOT / "policies", tmp_path / "policies")
    shutil.copytree(ROOT / "protocols", tmp_path / "protocols")
    (tmp_path / "protocols" / METHOD / filename).write_text("changed")
    with pytest.raises(s.InvalidSubmission, match="Frozen task bytes"):
        s.load_policy(tmp_path, METHOD)


def test_tower_defense_review_cases_are_explicitly_hypothetical():
    policy, _, _ = s.load_policy(ROOT, METHOD)
    data = json.loads((ROOT / "protocols" / METHOD / "review-cases.json").read_text())
    assert data["kind"] == "hypothetical_review_cases_not_run_evidence"
    assert len({c["id"] for c in data["cases"]}) == len(data["cases"])
    assert {c["criterion_id"] for c in data["cases"]} <= {c.id for c in policy.criteria}
    assert {c["expected"]["status"] for c in data["cases"]} == {
        "passed",
        "failed",
        "not_tested",
        "infra_error",
    }
    for case in data["cases"]:
        expected = case["expected"]
        assert case["observation"] and expected["reason"]
        assert (
            expected["score"]
            == {"passed": 10, "failed": 0, "not_tested": 0, "infra_error": None}[expected["status"]]
        )


@pytest.mark.parametrize("seconds,total", [(120, 100), (300, 100), (1950, 85), (3600, 70)])
def test_synthetic_v02_export_validates_and_recomputes_time(tmp_path, seconds, total):
    package, _, _ = synthetic_v02_package(tmp_path, seconds)
    result = s.validate(package, ROOT)
    assert result["structure_valid"], result
    assert result["kind"] == "synthetic_example"
    assert result["review_status"] == "unverified"
    assert result["attempts"][0]["recomputed_total"] == total
    assert result["attempts"][0]["measurement"]["core_success"] is True


def test_failed_time_gate_rejects_nonzero_delivery_time(tmp_path):
    package, record, policy = synthetic_v02_package(tmp_path, seconds=300)
    criteria = record["attempts"][0]["result"]["criteria"]
    combat = next(c for c in criteria if c["criterion_id"] == "combat-damage")
    combat.update(status="failed", score=0)
    recalculate(record, policy)
    save(package, record)
    result = s.validate(package, ROOT)
    assert not result["structure_valid"]
    assert any(err["code"] == "time_score" for err in result["errors"]), result

    time_item = next(c for c in criteria if c["criterion_id"] == "delivery-time")
    time_item.update(status="failed", score=0)
    recalculate(record, policy)
    save(package, record)
    checked = s.validate(package, ROOT)
    assert checked["structure_valid"], checked
    assert checked["attempts"][0]["recomputed_total"] == 62
    assert checked["attempts"][0]["measurement"]["core_success"] is False


def test_visual_agent_cannot_claim_visible_ui_access(tmp_path):
    package, record, _ = synthetic_v02_package(tmp_path, seconds=300)
    record["attempts"][0]["result"]["configuration"]["access_mode"] = "visible_ui"
    save(package, record)
    result = s.validate(package, ROOT)
    assert not result["structure_valid"]
    assert any(err["code"] == "evaluation_configuration" for err in result["errors"]), result


def test_infra_error_criterion_requires_null_total(tmp_path):
    package, record, policy = synthetic_v02_package(tmp_path, seconds=300)
    criteria = record["attempts"][0]["result"]["criteria"]
    wave = next(c for c in criteria if c["criterion_id"] == "wave-spawn")
    wave.update(status="infra_error", score=None)
    save(package, record)
    rejected = s.validate(package, ROOT)
    assert not rejected["structure_valid"], rejected

    recalculate(record, policy)
    save(package, record)
    accepted = s.validate(package, ROOT)
    assert accepted["structure_valid"], accepted
    assert accepted["attempts"][0]["recomputed_total"] is None
    assert accepted["attempts"][0]["measurement"]["core_success"] is None
