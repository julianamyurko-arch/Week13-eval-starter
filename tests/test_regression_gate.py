
"""Tests for the regression gate in Part 3 of the lab."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "evals"))

import run_evals  # noqa: E402


def test_gate_flags_case_that_used_to_pass():
    baseline = {"results": [{"id": "a", "passed": True}], "pass_rate": 1.0}
    current = {"results": [{"id": "a", "passed": False}], "pass_rate": 0.0}

    assert run_evals.regression_gate(baseline, current)


def test_gate_allows_identical_runs():
    report = {"results": [{"id": "a", "passed": True}], "pass_rate": 1.0}

    assert run_evals.regression_gate(report, report) == []


def test_gate_allows_new_case():
    baseline = {"results": [{"id": "a", "passed": True}]}
    current = {
        "results": [
            {"id": "a", "passed": True},
            {"id": "b", "passed": True}
        ]
    }

    assert run_evals.regression_gate(baseline, current) == []


def test_gate_allows_previously_failing_case_to_be_fixed():
    baseline = {"results": [{"id": "a", "passed": False}]}
    current = {"results": [{"id": "a", "passed": True}]}

    assert run_evals.regression_gate(baseline, current) == []
