#!/usr/bin/env python3
"""End-to-end runnable runner for the SkillVille Original Extension.

Executes:
  1. Margin & Disruption Engine over deterministic Project 4 carts + extension feeds.
  2. Cross-Layer Drift Sentinel across Projects 1-5 in workspace root.
  3. Read-only ADK Explainability brief.
  4. Saves verified machine-readable outputs to `evidence/` and `examples/`.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

EXT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = EXT_ROOT.parent
if str(EXT_ROOT) not in sys.path:
    sys.path.insert(0, str(EXT_ROOT))

from agent_extension.explainability_agent import run_offline_explainability_brief  # noqa: E402
from src.cross_layer_drift_sentinel import run_all_drift_checks  # noqa: E402
from src.margin_disruption_engine import evaluate_from_project4_data, summarize_decisions  # noqa: E402


def main() -> None:
    evidence_dir = EXT_ROOT / "evidence"
    examples_dir = EXT_ROOT / "examples"
    evidence_dir.mkdir(parents=True, exist_ok=True)
    examples_dir.mkdir(parents=True, exist_ok=True)

    evaluations = evaluate_from_project4_data(WORKSPACE_ROOT, EXT_ROOT)
    summary = summarize_decisions(evaluations)
    drift_checks = [d.to_dict() for d in run_all_drift_checks(WORKSPACE_ROOT)]
    brief = run_offline_explainability_brief(WORKSPACE_ROOT, EXT_ROOT)

    # 1. Write full JSON decision report
    report_json = {
        "extension": "AuraRetail Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel",
        "workspace_project_id": "gdp-event-nbamwt",
        "summary": summary,
        "evaluations": [e.to_dict() for e in evaluations],
    }
    (evidence_dir / "extension_decision_report.json").write_text(
        json.dumps(report_json, indent=2), encoding="utf-8"
    )

    # 2. Write CSV decision matrix
    csv_path = evidence_dir / "extension_decision_report.csv"
    fieldnames = list(evaluations[0].to_dict().keys()) if evaluations else []
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in evaluations:
            writer.writerow(item.to_dict())

    # 3. Write Cross-Layer Drift audit JSON
    drift_payload = {
        "total_checks": len(drift_checks),
        "passed": sum(1 for c in drift_checks if c["status"] == "PASS"),
        "failed": sum(1 for c in drift_checks if c["status"] == "FAIL"),
        "checks": drift_checks,
    }
    (evidence_dir / "cross_layer_drift_audit.json").write_text(
        json.dumps(drift_payload, indent=2), encoding="utf-8"
    )

    # 4. Write Example Input & Output
    first_approved = next((e for e in evaluations if e.decision == "APPROVE_REROUTE"), evaluations[0])
    first_blocked = next((e for e in evaluations if e.decision == "BLOCK_FALLBACK_DISRUPTED"), evaluations[0])
    sample_out = {
        "summary": summary,
        "representative_examples": {
            "approved_vip_reroute": first_approved.to_dict(),
            "blocked_disrupted_fallback": first_blocked.to_dict(),
        },
        "explainability_agent_mode": brief["mode"],
    }
    (examples_dir / "sample_cart_decision_output.json").write_text(
        json.dumps(sample_out, indent=2), encoding="utf-8"
    )

    print("=== EXTENSION EXECUTION SUMMARY ===")
    print(json.dumps(summary, indent=2))
    print("\n=== CROSS-LAYER DRIFT SENTINEL ===")
    for chk in drift_checks:
        print(f"  [{chk['status']}] {chk['check_id']}: {chk['detail']}")


if __name__ == "__main__":
    main()

