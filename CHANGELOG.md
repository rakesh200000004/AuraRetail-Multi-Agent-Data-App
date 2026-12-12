# Changelog

All notable changes to the **AuraRetail Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel** extension are documented in this file.

## [1.0.0] - 2026-12-12
### Added
- **New Datasets (`data/`):**
  - `sku_margin_cost_catalog.csv` (24 category/region margin & expedited reroute cost schedules, CC0-1.0 synthetic non-PII).
  - `carrier_weather_disruption_feed.csv` (24 hub/carrier congestion, weather severity & customs delay snapshots, CC0-1.0 synthetic non-PII).
  - Deterministic generator (`data/generate_extension_datasets.py`) and complete Dataset Card (`data/README_DATASETS.md`).
- **Margin-Adjusted Disruption Decision Engine (`src/margin_disruption_engine.py`):**
  - Computes `gross_margin_usd`, `reroute_execution_cost_usd`, `net_rescue_benefit_usd`, `margin_adjusted_evar_usd`, fallback hub disruption score, and deterministic guard decision (`APPROVE_REROUTE`, `BLOCK_FALLBACK_DISRUPTED`, `ESCALATE_LOW_MARGIN`, `PROCEED_NORMAL`, `ALREADY_RESCUED`).
- **Cross-Layer Drift & Governance Sentinel (`src/cross_layer_drift_sentinel.py`):**
  - Automated static + cross-repository contract checker auditing Projects 1–5 (`auraretail_ds` schemas, OKF v0.3 frontmatter/links, Iceberg time-travel null safety, AlloyDB Private IP parity with Project 5 `ipType`, Cloud Run `--no-allow-unauthenticated`, and isolated single MCP write tool).
- **Cloud-Ready Extension Assets:**
  - GoogleSQL BigQuery enrichment view (`sql/01_bq_margin_disruption_enrichment.sql`).
  - Read-only MCP Toolbox extension (`mcp_extension/tools_extension.template.yaml`) and ADK explainability agent (`agent_extension/explainability_agent.py`).
- **Brand-New Agent Skill & Documentation:**
  - `.agents/skills/auraretail-drift-finops-guard/SKILL.md` + `references/scoring_methodology.md`.
  - Architecture doc + generated SVG (`docs/ARCHITECTURE.md`, `docs/images/extension_architecture.svg`), technical blog (`docs/TECHNICAL_BLOG.md`), runnable demo (`scripts/run_extension_demo.py`), automated unit/integration tests (`tests/test_extension.py`), and captured evidence (`evidence/`).

