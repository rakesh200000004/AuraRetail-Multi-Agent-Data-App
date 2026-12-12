"""Read-Only FinOps & Disruption Explainability Specialist Agent.

Integrates cleanly alongside Project 5's Google ADK orchestrator (`auraretail_agent`)
using the 3 read-only MCP Toolbox tools defined in `mcp_extension/tools_extension.template.yaml`.
When running offline (pre-Cloud Run / pre-AlloyDB), falls back transparently to the
deterministic Python engine (`src/margin_disruption_engine.py`).
"""

from __future__ import annotations

from pathlib import Path
from src.cross_layer_drift_sentinel import run_all_drift_checks
from src.margin_disruption_engine import evaluate_from_project4_data, summarize_decisions

EXTENSION_AGENT_INSTRUCTION = """You are the AuraRetail FinOps Margin & Disruption Guard Agent.
You NEVER execute write mutations (never call alloydb_trigger_vip_reroute).
Your responsibilities are strictly advisory and explainable:
1. Verify Net Rescue Benefit: confirm gross_margin_usd exceeds hub_switch_cost_usd + carrier_upgrade_cost_usd by at least $25.00.
2. Verify Fallback Safety: block blind rerouting whenever fallback_warehouse_id has composite_disruption_score >= 0.60.
3. Verify Cross-Layer Drift: summarize any Knowledge Catalog, Iceberg, Private PSA, or Auth parity issues before recommending human approval.
"""


def try_build_adk_agent(toolbox_url: str = "http://127.0.0.1:5000", model: str = "gemini-3.8-flash"):
    """Build a Google ADK LlmAgent bound strictly to `finops_disruption_guard_toolset` when ADK is installed."""
    try:
        from google.adk.agents import LlmAgent  # type: ignore
        from toolbox_adk import ToolboxToolset  # type: ignore
    except ImportError:
        return None

    toolset = ToolboxToolset(server_url=toolbox_url, toolset_name="finops_disruption_guard_toolset")
    return LlmAgent(
        name="FinOpsDisruptionExplainabilityAgent",
        model=model,
        description="Evaluates net margin protection, fallback hub disruption safety, and cross-layer drift before VIP reroutes.",
        instruction=EXTENSION_AGENT_INSTRUCTION,
        tools=[toolset],
    )


def run_offline_explainability_brief(workspace_root: Path, extension_root: Path) -> dict:
    """Run deterministic local explainability analysis combining Projects 1-5 and extension datasets."""
    evaluations = evaluate_from_project4_data(workspace_root, extension_root)
    summary = summarize_decisions(evaluations)
    drift = [d.to_dict() for d in run_all_drift_checks(workspace_root)]
    return {
        "agent": "FinOpsDisruptionExplainabilityAgent",
        "mode": "offline_deterministic_verified",
        "write_tools_attached": 0,
        "summary": summary,
        "drift_checks": drift,
        "sample_recommendations": [e.to_dict() for e in evaluations[:5]],
    }

