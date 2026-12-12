# AuraRetail Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![SkillVille Season 17](https://img.shields.io/badge/Code_Vipassana-SkillVille_Season_17-1A73E8.svg)](https://codevipassana.dev)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-auraretail--drift--finops--guard-1E8E3E.svg)](.agents/skills/auraretail-drift-finops-guard/SKILL.md)

An original **SkillVille Season 17** engineering extension built on top of the five official AuraRetail multi-engine data and AI repositories (`Project01`–`Project05`) targeting Google Cloud project `gdp-event-nbamwt`.

- **Public GitHub Repository:** https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App
- **Reusable Agent Skill:** [`.agents/skills/auraretail-drift-finops-guard/SKILL.md`](.agents/skills/auraretail-drift-finops-guard/SKILL.md) ([open the Skill on GitHub](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App/blob/main/.agents/skills/auraretail-drift-finops-guard/SKILL.md))
- **Technical Article:** [Read the article draft](docs/TECHNICAL_BLOG.md) *(not yet published on Medium)*

---

## 1. Business Problem

Across the five base AuraRetail labs (`BigQuery` → `Knowledge Catalog` → `BigLake Apache Iceberg` → `AlloyDB PostgreSQL 18` → `Google ADK + MCP Toolbox`), an AI Operations Command Center detects Enterprise VIP (`cust_tier_cd = 1`) checkout risk and exposes an operator-gated rescue tool (`alloydb_trigger_vip_reroute`). Left unchecked, however, two production risks appear:

1. **FinOps & Cascading Fallback Blindness:** Rerouting solely on gross checkout value (`cart_total_usd`) can pay expedited warehouse-switch + air-freight surcharges on low-margin carts that destroy profit, or reroute a cart out of disrupted hub `WH-APAC-SIN` straight into fallback hub `WH-APAC-TYO` while `WH-APAC-TYO` itself is under severe weather/customs disruption.
2. **Cross-Layer Contract Drift:** A five-project lakehouse stack breaks silently if AlloyDB switches to Private IP (`ALLOYDB_PUBLIC_IP=false`) while MCP Toolbox keeps `ipType: public`, if Knowledge Catalog OKF links drift, if BigQuery Iceberg `FULL OUTER JOIN` deltas omit `COALESCE`, or if Cloud Run regresses to `--allow-unauthenticated`.

---

## 2. Solution & Objectives

This extension adds an additive, zero-write-mutation safety and governance layer on top of Projects 1–5:

- **FinOps Margin & External Hub Disruption Engine (`src/margin_disruption_engine.py`):** Computes exact `gross_margin_usd`, `reroute_execution_cost_usd`, `net_rescue_benefit_usd`, `margin_adjusted_evar_usd`, and fallback hub `composite_disruption_score` before any checkout write is ever proposed.
- **Cross-Layer Drift Sentinel (`src/cross_layer_drift_sentinel.py`):** Programmatically validates all 5 upstream AuraRetail projects for schema, OKF v0.3 link integrity, Iceberg SQL null safety, Private PSA ↔ `ipType=private` Direct VPC Egress & `--no-allow-unauthenticated` parity, IAM `--condition=None`, and single-write-tool MCP isolation.
- **Read-Only Explainability Copilot & Reusable Agent Skill:** Packages a read-only ADK explainability agent (`0` write tools), 3 `readOnlyHint: true` MCP Toolbox extension tools (`mcp_extension/tools_extension.template.yaml`), BigQuery enrichment SQL (`sql/01_bq_margin_disruption_enrichment.sql`), and a portable Antigravity/ADK Skill (`.agents/skills/auraretail-drift-finops-guard/SKILL.md`).

---

## 3. System Architecture & Visual Diagram

![AuraRetail Extension Architecture](docs/images/extension_architecture.svg)

PNG version for article uploads: [`docs/images/extension_architecture.png`](docs/images/extension_architecture.png).

Full architectural breakdown and Mermaid flow: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

### Technology Stack

| Layer | Technology / Component | Role in AuraRetail + Extension |
| :--- | :--- | :--- |
| **Analytics & ML (Project 1)** | Google BigQuery (`auraretail_ds`, US) | Core retail tables (`customers`, `orders`, `support_tickets`, `web_events`) and views (`v_customer_churn_features`, `v_daily_region_revenue`) |
| **Semantic Governance (Project 2)** | Dataplex / Knowledge Catalog (`us` / `us-central1`) | `auraretail-churn-context` OKF Context Set (`13` entries, `24` links), `3` DataProfile/AutoDQ scans, policy grounding (`FIN-POL-2026-04`) |
| **Zero-Copy Lakehouse (Project 3)** | BigLake Iceberg REST Catalog + Dataproc Spark `2.3` | Schema-evolved Iceberg tables (`warehouse_inventory`, `partner_shipments`, `carrier_sla_metrics`, `schema-id: 1`), Time Travel audit, `v_vip_fulfillment_risk` |
| **Operational Lakehouse (Project 4)** | AlloyDB for PostgreSQL 18 (`[private IP redacted]` Private-IP) | `bigquery_fdw`, `alloydb_sync` (`vip_reroute_queue`, `warehouse_inventory_mirror`), `USING iceberg` + Columnar Engine (`Usable`), `v_live_vip_checkout_guard` |
| **Multi-Agent App (Project 5)** | Google ADK + MCP Toolbox `v1.19.0` + Streamlit on Cloud Run | 4 ADK subagents, `4` data sources, `12` tools, `5` toolset groups, Secret Manager password injection, Direct VPC Egress (`--no-allow-unauthenticated`) |
| **Original Extension** | Python FinOps/Disruption Engine + Cross-Layer Drift Sentinel + ADK Copilot | Evaluates `CC0-1.0` margin & weather/customs telemetry (`24` + `24` rows), verifies `6/6` cross-layer invariants, exposes `3` read-only MCP extension tools |

---

## 4. End-to-End Integration Summary

- **BigQuery & AlloyDB Integration:** Project 4 bridges operational OLTP checkouts with BigQuery and Iceberg through three verified PostgreSQL 18 surfaces: live zero-copy `bigquery_fdw` (`ft_vip_fulfillment_risk`), scheduled `alloydb_sync` tables (`vip_reroute_queue` `6,060` rows, `warehouse_inventory_mirror` `48` rows), and Columnar-accelerated `USING iceberg` direct GCS tables (`carrier_sla_metrics_iceberg`, `historical_vip_fulfillment_log_iceberg`) joined into `public.v_live_vip_checkout_guard`.
- **Iceberg Integration:** Project 3 executes Spark Batch 1 (`createOrReplace()`) and Batch 2 (`schema-id: 1`, fixing `583` shipment rows and evolving `priority_reroute_eligible` + `restock_eta_days`), audited via BigQuery `FOR SYSTEM_TIME AS OF` time travel (`-127` VIP orders / `-$33,965.97` recovered on `CAR-SKYLINE`).
- **Multi-Agent Workflow & MCP Toolbox Integration:** Root coordinator (`auraretail_command_agent`) routes read-only grounding to `semantic_guardian_agent`, analytical risk queries to `lakehouse_analyst_agent`, and checkout inspection to `checkout_rescue_agent`. Across all `12` MCP tools in Project 5, **only `alloydb_trigger_vip_reroute`** binds `alloydb-action-source`. The extension appends `finops_disruption_guard_toolset` with `3` strictly `readOnlyHint: true` tools (`0` write tools).
- **Cloud Run Deployment Details (`gdp-event-nbamwt`, `us-central1`):**
  - Service: `auraretail-command-center` (`https://auraretail-command-center-mj2bagxleq-uc.a.run.app`), `--no-allow-unauthenticated`, IAM invoker access only, Direct VPC Egress (`default`/`default`/`private-ranges-only`), Secret Manager `auraretail-alloydb-password` (`v2`).
  - **Active revision:** `auraretail-command-center-00003-mpf` (`100%` traffic, includes high-contrast light-mode chat bubbles, accessible HTML tables, mobile `3.2rem` top header offset, and `Healthy` status chart color).
  - **Historical baseline revision (preserved):** `auraretail-command-center-00002-swj` (`100%` baseline prior to UI polish; `0` error logs).

---

## 5. Original Extension & Reusable Agent Skill

1. **Datasets (`data/`, `CC0-1.0` synthetic non-PII):**
   - [`data/sku_margin_cost_catalog.csv`](data/sku_margin_cost_catalog.csv) (`24` rows across `4` regions × `6` categories)
   - [`data/carrier_weather_disruption_feed.csv`](data/carrier_weather_disruption_feed.csv) (`24` hub telemetry rows computing `0.55 * weather_severity + 0.45 * customs_congestion`)
   - Full provenance & license card: [`data/README_DATASETS.md`](data/README_DATASETS.md)
2. **Decision Precedence (`FIN-POL-2026-04`):** `ALREADY_RESCUED` → `PROCEED_NORMAL` → `BLOCK_FALLBACK_DISRUPTED` (when fallback disruption `>= 0.60`) → `ESCALATE_LOW_MARGIN` (non-VIP or net rescue benefit `< $25.00`) → `APPROVE_REROUTE` (proposal only; never executes database writes).
3. **Reusable Agent Skill:** [`.agents/skills/auraretail-drift-finops-guard/SKILL.md`](.agents/skills/auraretail-drift-finops-guard/SKILL.md) with scoring formulas documented in [`.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md`](.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md).

---

## 6. Installation & Safe Local Reproduction

> **Scope Note:** All commands below run 100% locally with synthetic `CC0-1.0` datasets (`0` cloud spend, `0` database mutations). No `.env` file or GCP credentials are required for offline evaluation or tests.

### Prerequisites
- Python `3.11+` (`3.14` verified on Windows; `3.12` on Linux/Cloud Run)
- Optional parent workspace folders `Project01`–`Project05` for full Cross-Layer Drift Sentinel workspace checks

### Setup & Safe Configuration

```powershell
# Clone the public repository
git clone https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App.git
cd AuraRetail-Multi-Agent-Data-App

python -m pip install -r requirements.txt

# No .env file or cloud credentials are required for the offline demo.
# Keep any local credentials or private configuration out of Git.
```

### Run Extension Demo & Tests

```powershell
# 1. Regenerate deterministic extension datasets & architecture SVG
python data/generate_extension_datasets.py --output-dir data --seed 2026
python scripts/generate_architecture_svg.py

# 2. Run 40-cart FinOps + Disruption evaluation & 6/6 Cross-Layer Drift Sentinel
python scripts/run_extension_demo.py

# 3. Run full automated unit & drift fault-injection test suite (11 tests)
python -m unittest discover -s tests -v
```

**Reproducibility note:** This repository does not contain the sibling `Project01`–`Project05` workspaces. In the release-package review, 7 independent archive-only tests passed; the complete suite and 40-cart integration demo could not be rerun because required Project 4 files (including `Project04-AlloyDB-Lakehouse/data/generate_storefront_ops_data.py` and `infra/02_create_alloydb_cluster.sh`) are outside the uploaded archive. The supplied evidence records an earlier full-workspace run of 11/11 tests and the 40-cart results; these are historical results, not a fresh rerun from this repository alone.

---

## 7. Verified Metrics & Evidence Inventory

### Live Cloud Stack (`gdp-event-nbamwt`) vs Offline Extension Scope

| Layer / Deliverable | Scope & Mode | Verified Measured Output |
| :--- | :--- | :--- |
| **Projects 1–5 Local Validators** | `validate_project.py` (with Git Bash) | **PASS** across all 5 repositories (`0` secret/PII hits) |
| **Project 1 (BigQuery)** | Live Cloud (`auraretail_ds`, US) | `v_customer_churn_features`: `5,000` rows; `v_daily_region_revenue`: `1,415` rows (`$5,320,722.41` net revenue) |
| **Project 2 (Knowledge Catalog)** | Live Cloud (`auraretail-churn-context`) | `13` OKF entries, `4` published updates, `3` `SUCCEEDED` DataScans, `roles/dataplex.contentUser` bound |
| **Project 3 (BigLake Iceberg)** | Live Cloud (`auraretail_lakehouse.fulfillment`) | Spark Batch 1 & Batch 2 (`583` shipments fixed, `schema-id: 1`), Time Travel `-$33,965.97` recovered, `v_vip_fulfillment_risk` live |
| **Project 4 (AlloyDB PG 18)** | Live Private-IP (`[private IP redacted]`, Studio SQL `01`–`06`) | `bigquery_fdw`, `alloydb_sync` (`6,060` + `48`), `USING iceberg` + Columnar `Usable` (`Custom Scan (columnar scan)` `3.593 ms`), `v_live_vip_checkout_guard`, `verify_part4_end_to_end()` `6/6`, `$0.00` live mutations |
| **Project 5 (Cloud Run + UI Polish)** | Live Cloud (`auraretail-command-center-00003-mpf`, historical `00002-swj` preserved) + Chromium CDP (`1440px`/`768px`/`390px`) | `HTTP 403` unauth / `HTTP 200` auth, `0` error logs, Toolbox `4`/`12`/`5` on `127.0.0.1:5000`; `AppTest` + Chromium `0` console errors |
| **Original Extension Demo** | Offline Deterministic (`40` checkout carts) | `10` `APPROVE_REROUTE` (`$6,664.58` gross margin − `$770.40` fees = **`+$5,894.18` net benefit**), `16` `BLOCK_FALLBACK_DISRUPTED`, `6` `ESCALATE_LOW_MARGIN`, `8` `PROCEED_NORMAL`; **`$18,305.15` EVaR** |
| **Extension Unit Tests & Drift Sentinel** | Recorded full-workspace evidence plus archive-only rerun | **`11/11` was recorded in the supplied evidence; `7/7` isolated archive-only tests pass in this review.** The remaining integration tests require sibling Project 1–5 files not included in this ZIP. |

### Captured Sanitized Evidence Files (`evidence/`)
- [`evidence/extension_decision_report.json`](evidence/extension_decision_report.json) & [`evidence/extension_decision_report.csv`](evidence/extension_decision_report.csv)
- [`evidence/cross_layer_drift_audit.json`](evidence/cross_layer_drift_audit.json)
- [`evidence/test_execution_summary.json`](evidence/test_execution_summary.json)
- [`evidence/phase1_project2_publish_evidence.json`](evidence/phase1_project2_publish_evidence.json) – [`evidence/phase5_project5_cloud_run_evidence.json`](evidence/phase5_project5_cloud_run_evidence.json) *(historical baseline records including `00002-swj`)*
- [`evidence/phase6_final_verification_evidence.json`](evidence/phase6_final_verification_evidence.json) *(Project 4 SQL `01`–`06` & active Cloud Run `00003-mpf` verification)*
- [`examples/sample_cart_decision_input.json`](examples/sample_cart_decision_input.json) & [`examples/sample_cart_decision_output.json`](examples/sample_cart_decision_output.json)

---

## 8. Limitations & Optional Future Work

- Uses deterministic category-level margin priors and synthetic hub disruption telemetry (`CC0-1.0`); optional BigQuery view deployment (`sql/01_bq_margin_disruption_enrichment.sql` creating `v_vip_margin_disruption_evar`) and live MCP extension server attachment remain unexecuted future work.
- Future enhancements include per-SKU real-time landed COGS integration and Pub/Sub carrier webhook streaming.

---

## 9. License & Attribution

Licensed under the [Apache 2.0 License](LICENSE). Extends the five Code Vipassana SkillVille Season 17 AuraRetail repositories (`project-01-data-science-agent`, `project-02-knowledge-catalog-semantics`, `project-03-borderless-lakehouse`, `project-04-alloydb-lakehouse-sync`, and `project-05-adk-mcp-app`) originally authored by Abirami Sukumaran. Not affiliated with or endorsed by Google Cloud.
