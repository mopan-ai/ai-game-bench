"""Method identity and export contract tests for tactical roguelike v1.

No game is generated, hosted or played by these tests.
"""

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
METHOD = "tactical-roguelike-browser-pilot-v1"
UX = {"readability", "guidance", "feedback", "presentation"}


@pytest.fixture(autouse=True)
def offline_only(monkeypatch):
    def forbidden(*args, **kwargs):
        pytest.fail("Protocol tests must stay completely offline")

    monkeypatch.setattr(socket, "create_connection", forbidden)
    monkeypatch.setattr(socket, "getaddrinfo", forbidden)
    monkeypatch.setattr(socket.socket, "connect", forbidden)


def recalculate(record, policy):
    result = record["attempts"][0]["result"]
    scores = {v["criterion_id"]: v["score"] for v in result["criteria"]}
    result["total"] = round(sum(c.weight * scores[c.id] / 10 for c in policy.criteria), 6)


def save(package: Path, record: dict) -> None:
    (package / "manifest.json").write_bytes(s.encode(record))


def rewrite_events(package: Path, record: dict, filename: str, edit) -> None:
    events = [json.loads(line) for line in (package / filename).read_text().splitlines()]
    edit(events)
    data = b"\n".join(json.dumps(e).encode() for e in events) + b"\n"
    (package / filename).write_bytes(data)
    entry = next(f for f in record["files"] if f["path"] == filename)
    entry.update(sha256=s.digest(data), bytes=len(data))
    save(package, record)


def synthetic_package(tmp_path: Path, seconds: int = 1950):
    """Create an offline synthetic public-submission/0.2 record for arithmetic checks."""
    policy, sha, prompt = s.load_policy(ROOT, METHOD)
    record = json.loads((EXAMPLE / "manifest.json").read_text())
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
        kind="public_url",
        url="https://example.com/synthetic-tactical-roguelike",
        bundle_sha256=None,
    )
    instr_name = "evaluator-instructions.md"
    instr_bytes = b"Synthetic public evaluator instructions. No actual game or model was run.\n"
    attempt["result"].update(
        mode="agent_visual",
        model="synthetic-judge-version-1",
        creation_context_hidden=False,
        configuration={
            "harness_version": "synthetic-harness-1",
            "effort": "synthetic-medium",
            "instructions_file": instr_name,
            "instructions_sha256": s.digest(instr_bytes),
            "tools": [{"name": "synthetic-input", "version": "1"}],
            "access_mode": "screenshot_only",
            "browser": "synthetic-browser",
            "browser_version": "1",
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
            "reason": "Synthetic arithmetic fixture, not a real gameplay observation.",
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
    package = tmp_path / METHOD
    package.mkdir(parents=True, exist_ok=True)
    blobs = {
        "creation.jsonl": b"\n".join(json.dumps(e).encode() for e in creation) + b"\n",
        "evaluation.jsonl": b"\n".join(json.dumps(e).encode() for e in evaluation) + b"\n",
        "observations.txt": b"Synthetic format fixture. No game or browser was run.",
        instr_name: instr_bytes,
    }
    for name, data in blobs.items():
        (package / name).write_bytes(data)
    record["files"] = [
        {"path": name, "sha256": s.digest(data), "bytes": len(data)} for name, data in blobs.items()
    ]
    save(package, record)
    return package, record, policy


def reject(package: Path, code: str) -> None:
    result = s.validate(package, ROOT)
    assert not result["structure_valid"], result
    assert result["errors"][0]["code"] == code, result


def test_tactical_roguelike_method_is_pinned_platform_neutral_and_not_executable():
    policy, sha, prompt = s.load_policy(ROOT, METHOD)
    directory = ROOT / "protocols" / METHOD
    assert tomllib.loads((directory / "task.toml").read_text())["protocol"]["status"] == "proposed"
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
    core = [c for c in policy.criteria if not c.allow_partial]
    assert len(core) == 10
    assert sum(c.weight for c in core) == 60
    assert sum(c.weight for c in policy.criteria if c.id in UX) == 10
    assert next(c.weight for c in policy.criteria if c.id == "delivery-time") == 30
    assert sum(c.weight for c in policy.criteria) == 100
    assert policy.time_score.full_credit_seconds == 300
    assert set(policy.time_score.required_passes) == {
        "ready",
        "grid-movement",
        "enemy-turn",
        "combat-attack",
    }
    assert not (ROOT / "datasets" / METHOD).exists()
    with pytest.raises(ValueError, match="existing directory"):
        cli.task_directory(ROOT, METHOD)


@pytest.mark.parametrize("filename", ["instruction.md", "rubric.json", "evaluation.md"])
def test_tactical_roguelike_edits_break_frozen_identity(tmp_path, filename):
    for directory in ("policies", "protocols"):
        shutil.copytree(ROOT / directory, tmp_path / directory)
    (tmp_path / "protocols" / METHOD / filename).write_text("tampered")
    with pytest.raises(s.InvalidSubmission, match="Frozen task bytes"):
        s.load_policy(tmp_path, METHOD)


def test_tactical_roguelike_review_cases_are_explicitly_hypothetical():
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


@pytest.mark.parametrize("seconds,total", [(60, 100), (300, 100), (1950, 85), (3600, 70)])
def test_tactical_roguelike_synthetic_time_recomputation(tmp_path, seconds, total):
    package, _, _ = synthetic_package(tmp_path, seconds)
    result = s.validate(package, ROOT)
    assert result["structure_valid"], result
    assert result["kind"] == "synthetic_example"
    assert result["review_status"] == "unverified"
    attempt = result["attempts"][0]
    assert attempt["recomputed_total"] == total
    assert attempt["measurement"]["core_success"] is True
    assert attempt["measurement"]["core_checks"]["total"] == 10
    assert attempt["measurement"]["core_checks"]["passed"] == 10


def test_tactical_roguelike_time_gates_block_speed_credit(tmp_path):
    package, record, policy = synthetic_package(tmp_path, 60)
    original = json.loads(json.dumps(record))
    for gate in policy.time_score.required_passes:
        record = json.loads(json.dumps(original))
        by_id = {v["criterion_id"]: v for v in record["attempts"][0]["result"]["criteria"]}
        by_id[gate].update(status="not_tested", score=0, evidence_events=[])
        recalculate(record, policy)
        save(package, record)
        reject(package, "time_score")
        by_id["delivery-time"].update(status="failed", score=0)
        recalculate(record, policy)
        save(package, record)
        result = s.validate(package, ROOT)
        assert result["structure_valid"], result
        assert result["attempts"][0]["recomputed_total"] < 70


@pytest.mark.parametrize(
    "mutation,code",
    [
        ("missing-criterion", "criteria"),
        ("missing-evidence", "missing_evidence"),
        ("partial-core", "score"),
        ("forged-total", "total"),
        ("forged-policy", "policy"),
        ("deterministic-claim", "source"),
        ("second-attempt", "attempts"),
    ],
)
def test_tactical_roguelike_invalid_claims_rejected(tmp_path, mutation, code):
    package, record, _ = synthetic_package(tmp_path)
    attempt = record["attempts"][0]
    match mutation:
        case "missing-criterion":
            attempt["result"]["criteria"].pop()
        case "missing-evidence":
            attempt["result"]["criteria"][0]["evidence_events"] = []
        case "partial-core":
            attempt["result"]["criteria"][0].update(status="partial", score=5)
        case "forged-total":
            attempt["result"]["total"] = 99
        case "forged-policy":
            record["policy_sha256"] = "0" * 64
        case "deterministic-claim":
            attempt["result"]["mode"] = "deterministic"
        case "second-attempt":
            record["attempts"].append(json.loads(json.dumps(attempt)))
    save(package, record)
    reject(package, code)


@pytest.mark.parametrize(
    "outcome", ["build_failure", "timeout", "auth_failure", "infrastructure_error"]
)
def test_tactical_roguelike_failure_and_infra_error_distinction(tmp_path, outcome):
    package, record, _ = synthetic_package(tmp_path, seconds=3600 if outcome == "timeout" else 1950)
    attempt = record["attempts"][0]
    attempt.update(outcome=outcome, artifact=None)
    invalid = outcome in {"auth_failure", "infrastructure_error"}
    for verdict in attempt["result"]["criteria"]:
        verdict.update(
            status="infra_error" if invalid else "not_tested",
            score=None if invalid else 0,
            evidence_events=[],
        )
    attempt["result"]["total"] = None if invalid else 0
    rewrite_events(
        package, record, "creation.jsonl", lambda es: es[-1].update(kind=outcome, artifact_id=None)
    )
    rewrite_events(
        package, record, "evaluation.jsonl", lambda es: [e.update(artifact_id=None) for e in es]
    )
    result = s.validate(package, ROOT)
    assert result["structure_valid"], result
    assert result["attempts"][0]["recomputed_total"] == (None if invalid else 0)


def test_tactical_roguelike_changed_prompt_and_repair_rejected(tmp_path):
    for mutation, code in [("changed-prompt", "prompt"), ("repair", "repair_policy")]:
        package, record, _ = synthetic_package(tmp_path / mutation)

        def edit(events, mut=mutation):
            if mut == "changed-prompt":
                events[1]["prompt"] += " Extra hint."
            else:
                events.insert(
                    2,
                    {
                        "seq": 3,
                        "id": "c-repair",
                        "at": events[1]["at"],
                        "kind": "repair",
                        "detail": "Synthetic unauthorized repair",
                        "evidence": ["observations.txt"],
                    },
                )
            for seq, event in enumerate(events, 1):
                event["seq"] = seq

        rewrite_events(package, record, "creation.jsonl", edit)
        reject(package, code)
