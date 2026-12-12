# Building AuraRetail: An Agentic Retail Data Platform with Google Cloud, AlloyDB and Multi-Agent AI

*From federated retail data and VIP checkout protection to an AI-powered command center and a reusable financial drift detection skill.*

**Category:** Code Vipassana — SkillVille Season 17 (*Blog with GitHub Repository & Agent Skill*)
**Target Cloud Project:** `gdp-event-nbamwt` (BigQuery + Knowledge Catalog + BigLake Apache Iceberg + AlloyDB for PostgreSQL 18 + Google ADK & MCP Toolbox on Cloud Run)
**Suggested Medium Tags:** `Google Cloud`, `AI Agents`, `Data Engineering`, `AlloyDB`, `Multi-Agent Systems`

> **Executive Summary:** Building reliable agentic data applications requires more than connecting an LLM to a database. Across five integrated layers on Google Cloud (`gdp-event-nbamwt`) and an original safety extension (`AuraRetail-Multi-Agent-Data-App`), AuraRetail pairs zero-copy BigQuery/Iceberg analytics and sub-millisecond AlloyDB PostgreSQL 18 operational views with two deterministic guardrails: a **FinOps Margin & External Hub Disruption Engine** (`40` checkout carts evaluated offline; **`+$5,894.18`** approved net rescue benefit across `10` VIP interventions while blocking `16` unsafe fallback reroutes) and a **Cross-Layer Drift Sentinel** (the supplied historical evidence records **`6/6`** contract checks and **`11/11`** full-workspace tests; a later isolated archive review independently passed **`7/7`** tests). Live Projects 1–5 run on Google Cloud (active Cloud Run revision `auraretail-command-center-00003-mpf`; historical baseline `00002-swj` preserved), while the extension evaluation operates deterministically offline using non-PII `CC0-1.0` datasets and keeps operational cart mutations safely gated.

---

## 1. Introduction

Enterprise retail operations rarely fail in a single database. A delayed VIP shipment typically begins as an upstream inventory stockout or regional carrier SLA degradation, surfaces hours later inside an executive analytical warehouse, and hits revenue at the exact second a high-value customer clicks **Place Order** at checkout.

In the **SkillVille Season 17** AuraRetail architecture, five specialized components work together to close that loop: analytical churn and revenue modeling in BigQuery (`Project01`), semantic governance in Knowledge Catalog (`Project02`), open lakehouse storage on BigLake Apache Iceberg (`Project03`), federated + real-time operational state in AlloyDB for PostgreSQL 18 (`Project04`), and a multi-agent copilot built with Google ADK and MCP Toolbox on Cloud Run (`Project05`).

Yet connecting these five engines introduces a second generation of engineering challenges: **economic profitability**, **cascading hub failures**, and **cross-layer configuration drift**. This case study documents how Projects 1–5 were built and verified end-to-end on Google Cloud, and how an original extension — **AuraRetail Drift-FinOps Guard** — enforces deterministic financial, disruption, and infrastructure safeguards before any customer order is touched.

---

## 2. The Business Problem

When an Enterprise VIP (`cust_tier_cd = 1`) checkout cart encounters a warehouse stockout or `TIER_1_BREACH_WATCH` carrier risk, the baseline workflow exposes `alloydb_trigger_vip_reroute`, an action tool backed by a transactional PostgreSQL 18 stored procedure (`public.trigger_vip_priority_reroute`). Left without upstream economic and infrastructure guardrails, two practical failure modes emerge:

1. **Unprofitable Interventions & Cascading Hub Congestion:** Evaluating risk purely on gross cart revenue (`cart_total_usd`) can approve `$90+` in expedited inter-warehouse transfer and priority air fees on an order whose gross margin is only `$45` — destroying net profitability. Worse, blindly rerouting disrupted carts from hub `WH-APAC-SIN` into fallback hub `WH-APAC-TYO` while `WH-APAC-TYO` is experiencing typhoon weather or customs congestion turns one SLA miss into a double failure.
2. **Silent Cross-Layer Contract Drift:** Across five coupled services, small configuration mismatches fail silently or compromise security — for example, hardening AlloyDB to Private-IP-only (`ALLOYDB_PUBLIC_IP=false`) while leaving MCP Toolbox configured with `ipType: public`, omitting `COALESCE` guards in Iceberg `FULL OUTER JOIN` time-travel audits, or unintentionally exposing Cloud Run without `--no-allow-unauthenticated`.

---

## 3. Solution Overview

AuraRetail solves real-time checkout protection through a unified five-stage data-to-agent architecture, extended by an additive read-only decision and governance layer:

![AuraRetail Five-Project Architecture & Original Extension Overview](images/extension_architecture.png)
*Figure 1: End-to-end AuraRetail architecture combining live Projects 1–5 (`gdp-event-nbamwt`) with the original Margin-Aware Disruption Engine, Cross-Layer Drift Sentinel, read-only Explainability Copilot, and reusable `auraretail-drift-finops-guard` Agent Skill.*

At a high level:
- **Analytical & Semantic Grounding (`Projects 1–2`):** BigQuery aggregates customer churn and regional net revenue (`rev_adj_flg = 'N' AND net_amount_usd > 0`), while Knowledge Catalog publishes structured Open Knowledge Format (OKF v0.3) Context Sets and automated DataQuality/DataProfile metadata.
- **Borderless Lakehouse (`Project 3`):** Managed Spark (`v2.3`) materializes Apache Iceberg tables on Google Cloud Storage via the BigLake REST Catalog, enabling schema evolution (`schema-id: 1`) and GoogleSQL time-travel auditing.
- **Operational + Lakehouse Convergence (`Project 4`):** AlloyDB for PostgreSQL 18 (Private-IP-only; address withheld from public documentation) converges live checkout tables with `bigquery_fdw`, `alloydb_sync`, and Columnar-Engine-accelerated `USING iceberg` foreign/direct tables into `public.v_live_vip_checkout_guard`.
- **Multi-Agent App (`Project 5`) & Extension Guard (`AuraRetail-Multi-Agent-Data-App`):** MCP Toolbox `v1.19.0` serves `4` sources and `12` tools to `4` Google ADK subagents behind an authenticated Streamlit Command Center on Cloud Run, while the extension supplies deterministic margin math, fallback hub gating, and cross-layer drift checks.

---

## 4. Architecture Deep Dive

| Layer | Service / Engine | Implementation Highlights |
| :--- | :--- | :--- |
| **Data Warehouse** | BigQuery (`auraretail_ds`, US) | `customers`, `orders`, `support_tickets`, `web_events` + `v_customer_churn_features`, `v_daily_region_revenue` |
| **Governance** | Knowledge Catalog (`us`, `us-central1`) | `auraretail-churn-context` (`13` OKF entries, `24` links), `3` DataScans, `roles/dataplex.contentUser` bound |
| **Lakehouse Storage** | BigLake Iceberg REST Catalog + GCS | `auraretail_lakehouse.fulfillment` (`warehouse_inventory`, `partner_shipments`, `carrier_sla_metrics`) |
| **Operational DB** | AlloyDB PostgreSQL 18 (`us-central1`) | Private PSA range (`[private IP redacted]`, zero public IP), `bigquery_fdw`, `alloydb_sync`, `google_columnar_engine` |
| **Tool Protocol** | MCP Toolbox `v1.19.0` (`127.0.0.1:5000`) | `4` sources (`bigquery`, `dataplex`, `alloydb-readonly`, `alloydb-action`), `12` base tools + `3` read-only extension tools |
| **Agent Platform** | Google ADK + Streamlit on Cloud Run | `auraretail_command_agent` + `3` specialists; Direct VPC Egress (`private-ranges-only`), `--no-allow-unauthenticated`, Secret Manager |

---

## 5. Building the Data Foundation (Projects 1–4 Verified on Cloud)

### BigQuery Analytics & Knowledge Catalog Governance
In `gdp-event-nbamwt.auraretail_ds`, four operational retail tables (`customers`: `5,000` rows, `orders`: `29,300` rows, `support_tickets`: `2,493` rows, `web_events`: `43,614` rows) feed two analytical views:
- `v_customer_churn_features` (`5,000` rows): Preserves exact customer tier behavior (`Tier 1`: `943` @ `12.09%` churn, `Tier 2`: `1,667` @ `17.1%`, `Tier 3`: `2,390` @ `23.68%`).
- `v_daily_region_revenue` (`1,415` rows): Totals **`$5,320,722.41`** in net revenue across `North America`, `Europe`, `APAC`, and `LATAM`.

Project 2 grounds these objects inside Knowledge Catalog Context Set `auraretail-churn-context` (`13` published OKF entries across `assets`, `concepts`, `policies`, `documents`, and `agents`), backed by `3` succeeded DataProfile/AutoDQ scans and `roles/dataplex.contentUser` least-privilege access for both the human operator and the Project 5 service account (`auraretail-part5-sa`).

### Apache Iceberg Ingestion, Schema Evolution & Time Travel
Project 3 executes two Serverless Spark `2.3` batches over the BigLake Iceberg REST Catalog (`auraretail_lakehouse.fulfillment`):
1. **Batch 1 (`createOrReplace()`):** Creates `warehouse_inventory` (`48` rows), `partner_shipments` (`30,000` rows), and `carrier_sla_metrics` (`16` rows).
2. **Batch 2 (ACID Update & Evolution):** Updates `583` shipment rows for batch `BATCH-2026-Q3` and evolves the table schema (`schema-id: 1`) with `priority_reroute_eligible` and `restock_eta_days`.
3. **BigQuery Zero-Copy Join & Time Travel:** Using `FOR SYSTEM_TIME AS OF`, BigQuery compares current vs. Batch 1 snapshots cleanly (with `COALESCE(..., 0)` around subtraction deltas), recovering **`127` VIP orders (`-$33,965.97` risk delta on `CAR-SKYLINE`)** and surfacing `6,060` rows in `auraretail_ds.v_vip_fulfillment_risk`.

### AlloyDB PostgreSQL 18 Multi-Pattern Integration
Inside Private-IP AlloyDB cluster `auraretail-pg18-cluster` (`[private IP redacted]`, verified via AlloyDB Studio across SQL scripts `01`–`06`), all three lakehouse integration surfaces operate side by side:
- **Pattern 1 (`bigquery_fdw`):** `bigquery_server` mounts live zero-copy foreign tables `ft_vip_fulfillment_risk` and `ft_partner_shipments_iceberg` (`6.4 s` initial federated join across `5` VIP carts & `9` Iceberg lanes).
- **Pattern 2 (`alloydb_sync`):** Imports a writable operational queue `public.vip_reroute_queue` (`6,060 / 6,060` rows, job `e5697fc1`) and scheduled mirror `public.warehouse_inventory_mirror` (`48 / 48` rows, job `ff83ffdd`) for `< 2 ms` heap queries.
- **Pattern 3 (`USING iceberg` + Columnar Engine):** Mounts `carrier_sla_metrics_iceberg` (`16` rows) and `historical_vip_fulfillment_log_iceberg` (`5,000` rows), both reporting `status = Usable` in `g_columnar_relations` with `EXPLAIN (ANALYZE, COSTS OFF)` verifying `Custom Scan (columnar scan)` at **`3.593 ms`**.

```sql
-- Verified live inside Private-IP AlloyDB PG 18 Studio (06_verify_part4_end_to_end.sql)
SELECT * FROM public.verify_part4_end_to_end();
```

| Pattern Surface | Storage / Cache | Measured Latency | Result Rows | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `1. bigquery_fdw (live view)` | Zero-copy (via BQ) | `1505.67 ms` | `4` | Real-time federated view |
| `2a. alloydb_sync (1h mirror)` | Local AlloyDB heap | `0.48 ms` | `4` | Read-only mirror |
| `2b. alloydb_sync (writable queue)` | Local AlloyDB heap | `1.73 ms` | `6,060` | Writable imported table |
| `3. USING iceberg (Columnar Engine)` | `status=Usable` | `6.73 ms` | `16` | Direct GCS Iceberg scan (`Custom Scan (columnar scan)` verified in SQL04) |
| `4. Unified Checkout Guard View` | OLTP + Sync + Iceberg | `408.34 ms` | `4` | Part 5 MCP ready |
| `5. VIP Priority Interventions` | Local OLTP audit ledger | `0.62 ms` | `0` | **Verified untouched: `Revenue protected: $0.00`** |

---

## 6. Real-Time VIP Checkout Protection & Safety Boundaries

Project 4 joins live operational carts (`live_checkout_carts`), customer tiers (`storefront_customers`), synchronized inventory mirrors, and direct Iceberg carrier metrics into `public.v_live_vip_checkout_guard`. Across all `6` live carts in `AlloyDB Studio`:
- `3` carts (`$6,594.00`) recommend `AUTO_REROUTE_HUB_AND_CARRIER`
- `1` cart (`$1,890.00`) recommends `AUTO_REROUTE_HUB_ONLY`
- `1` cart (`$1,280.00`) recommends `UPGRADE_CARRIER_PRIORITY`
- `1` cart (`$420.00`) recommends `PROCEED_NORMAL`

The companion procedure `public.trigger_vip_priority_reroute()` enforces `SELECT ... FOR UPDATE` row locking and a `v_rec.cart_status <> 'CHECKOUT_OPEN'` guard before writing to `vip_priority_interventions`. During all automated validation and cloud verification runs, operational cart mutations were **intentionally withheld** (the sample `CALL` in rendered SQL `05` stayed commented out, keeping `Revenue protected: $0.00` and all carts intact).

---

## 7. Building the Multi-Agent Command Center

Project 5 orchestrates a four-agent Google ADK hierarchy (`auraretail_command_agent` delegating to `semantic_guardian_agent`, `lakehouse_analyst_agent`, and `checkout_rescue_agent`) talking to MCP Toolbox `v1.19.0` over container-local loopback (`http://127.0.0.1:5000`). Tool permissions follow strict least privilege:
- `11` of `12` tools bind read-only sources (`bigquery-lakehouse-source`, `knowledge-catalog-source`, and `alloydb-readonly-source` with `readOnly: true` and `annotations.readOnlyHint: true`).
- Only `alloydb_trigger_vip_reroute` binds `alloydb-action-source`.

In our recent UI engineering pass (`app/command_center.py`, revision `00003-mpf`), we resolved dark-mode contrast regressions, replaced canvas-rendered grids with HTML-escaped sticky-header accessible tables (`.aura-table`), fixed inline code chip wrapping in markdown replies, added distinct user (`#E8F0FE`) vs. assistant (`#FFFFFF`) message styling, assigned Google Blue (`#4285F4`) to the `Healthy` status bar legend, and added `1024px` tablet (`2x2`) and `640px` mobile (`3.2rem` header offset, `44px` full-width buttons, horizontal scroll containers) breakpoints.

*Visual evidence note: the uploaded source archive contains the architecture SVG but does not include the referenced SQL Studio or responsive UI screenshots. Those screenshots are therefore not embedded here; add them to the Medium article only if separately available and sanitized.*

---

## 8. Building the AuraRetail Drift-FinOps Guard Skill

To package these operational safeguards into a reusable engineering workflow, we built `AuraRetail-Multi-Agent-Data-App` alongside a custom Agent Skill at `.agents/skills/auraretail-drift-finops-guard/SKILL.md`.

### Why This Extension Exists
1. **Two New Synthetic Datasets (`CC0-1.0`, zero PII):**
   - `data/sku_margin_cost_catalog.csv` (`24` rows): Regional/category gross margins (`gross_margin_pct`) and expedited rescue surcharges (`hub_switch_cost_usd + carrier_upgrade_cost_usd`) aligned to `FIN-POL-2026-04`.
   - `data/carrier_weather_disruption_feed.csv` (`24` rows): Composite disruption telemetry (`0.55 * weather_severity + 0.45 * customs_congestion`), flagging `CRITICAL_DISRUPTION` at `>= 0.60`.
2. **Deterministic Margin & Disruption Decision Engine (`src/margin_disruption_engine.py`):**
   Evaluates every cart through a strict five-step precedence (`ALREADY_RESCUED` → `PROCEED_NORMAL` → `BLOCK_FALLBACK_DISRUPTED` → `ESCALATE_LOW_MARGIN` → `APPROVE_REROUTE`).
3. **Cross-Layer Drift Sentinel (`src/cross_layer_drift_sentinel.py`):**
   Audits all `5` repositories statically for legacy ID leaks, OKF v0.3 structure (`13` entries / `24` links), Iceberg `COALESCE` safety, Private PSA ↔ `ipType="private"` + Direct VPC Egress + `--no-allow-unauthenticated` parity, IAM `--condition=None`, and strict single-write-tool isolation.
4. **Read-Only MCP & Explainability Agent:**
   Provides `3` `readOnlyHint: true` tools under `finops_disruption_guard_toolset` (`mcp_extension/tools_extension.template.yaml`) and `agent_extension/explainability_agent.py` (`0` write tools attached).

---

## 9. Testing and Validation

All extension evaluations ran deterministically offline across Project 4's `40`-cart dataset combined with the new `CC0-1.0` margin and disruption tables. *Note: Synthetic demonstration metrics measure deterministic policy behavior on seeded scenarios (`seed=2026`) rather than live production customer financials.*

### Verified Aggregate Results (`40`-Cart Triage)

| Metric / Outcome | Measured Value | Engineering Meaning |
| :--- | :--- | :--- |
| **`APPROVE_REROUTE`** | `10` carts (`$6,664.58` gross margin, `$770.40` rescue fee) | VIP carts with positive net rescue benefit (`>= $25.00`) and healthy fallback hubs |
| **Approved Net Rescue Benefit** | **`+$5,894.18`** | Net gross margin preserved after subtracting expedited hub & carrier fees |
| **`BLOCK_FALLBACK_DISRUPTED`** | `16` carts | Prevented cascading failures by blocking reroutes into disrupted fallback hubs (`>= 0.60`) |
| **`ESCALATE_LOW_MARGIN`** | `6` carts | Non-VIP or thin-margin orders withheld from blind automated spending |
| **`PROCEED_NORMAL`** | `8` carts | Carriers compliant and assigned hubs operating below `0.45` disruption |
| **Total Margin-Adjusted EVaR** | **`$18,305.15`** | Total exposed economic margin quantified across disrupted carts |

### Representative Cart Case Studies
- **`CART-2026-0001` (`APPROVE_REROUTE`):** Enterprise VIP (`cust_tier_cd = 1`) Electronics checkout (`$3,097.16`) assigned to disrupted `WH-EU-FRA` (`0.774`) / `CAR-EUROFAST`. Gross margin (`$761.90`) minus rescue fee (`$94.40`) yields **`+$667.50` net rescue benefit**, safely eligible to route to healthy fallback `WH-EU-AMS` (`0.179`).
- **`CART-2026-0003` (`BLOCK_FALLBACK_DISRUPTED`):** High-value APAC Electronics VIP checkout (`$3,625.24`, `$924.44` gross margin) at `WH-APAC-SIN` (`0.808`). Instead of blindly rerouting, the engine blocks the action because fallback `WH-APAC-TYO` carries disruption score **`0.663 >= 0.60`** (*Typhoon Outer Feeder Advisory*).

### Test & Validator Matrix
- **Base Project 1–5 Validators (`validate_project.py`):** **PASS** across all `5` repositories (`0` secret/PII hits).
- **Extension Automated Suite (`unittest`):** The supplied full-workspace evidence records **`11/11` `OK`**, including a Cloud Run authentication fault-injection test. In an archive-only rerun during this review, **`7/7` independent tests passed**; the remaining integration tests require sibling Project 1–5 files not included in this repository.
- **Cross-Layer Drift Sentinel (`run_extension_demo.py`):** The supplied final evidence records **`6/6` checks `PASS`**. A fresh full demo could not be rerun from this archive alone because its Project 4 parent-workspace generator is not included.
- **UI Verification (`AppTest` + Headless Chromium CDP):** **`0` exceptions / `0` console errors** across `1440px`, `768px`, and `390px` viewports.

---

## 10. Deployment and Operational Lessons

Transparency between live cloud execution and offline extension evaluation is central to reproducible engineering:
- **Live Cloud Infrastructure (`gdp-event-nbamwt`):** Projects 1–5 are deployed and verified on Google Cloud — BigQuery analytics views, Knowledge Catalog (`13` entries), BigLake Spark batches (`schema-id: 1`), Private-IP AlloyDB PG 18 (`[private IP redacted]`, SQL `01`–`06`), and Cloud Run service `auraretail-command-center`.
- **Cloud Run Revision History:** **Active revision `auraretail-command-center-00003-mpf`** (`100%` traffic) delivers the contrast, table, and responsive UI fixes while preserving IAM (`--no-allow-unauthenticated`, `roles/run.invoker`), Direct VPC Egress (`private-ranges-only`), and `0` error logs. **Historical baseline revision `auraretail-command-center-00002-swj`** (`0%` traffic) remains preserved untouched in revision history.
- **Offline Extension Demonstration:** The FinOps Decision Engine (`40` carts), Drift Sentinel (`6/6`), and Explainability Copilot run 100% locally on deterministic `CC0-1.0` datasets (`$0` extra cloud cost, zero live cart mutations).

---

## 11. Challenges and Lessons Learned

Several real-world obstacles surfaced while hardening the integrated stack:
1. **CRLF Line Endings & Shell Portability:** Deploying from Windows onto Linux Cloud Run exposed an initial `exit(127)` failure in `entrypoint.sh` and bash `source ".env"` issues from `\r\n` endings; normalizing LF endings (`Dockerfile` + `.env`) eliminated container boot crashes (`00002-swj` onward).
2. **AlloyDB PG 18 `EXPLAIN` Casing Detail:** `verify_part4_end_to_end()` checked case-sensitively for `'ColumnarScan'` even though PG 18 emits lowercase `Custom Scan (columnar scan)` — verifying `EXPLAIN (ANALYZE, COSTS OFF)` directly in SQL04 (`3.593 ms`) proved columnar execution conclusively without patching upstream lab semantics.
3. **Dark-Mode CSS & `<canvas>` Data Grids:** Simply setting `.stApp { background: #F8F9FA }` fails when browsers default to dark mode, leaving markdown text white and `<canvas>`-backed `st.dataframe` grids dark-themed. Explicit light CSS custom properties, `[data-testid="stChatMessageAvatarUser"]` selectors, accessible HTML tables, and `3.2rem` mobile header padding fixed contrast cleanly across viewports.
4. **Egress Proxy WebSocket Constraints:** Automated terminal HTTP proxies often disallow `ws://` / `wss://` upgrade headers (`HTTP 403 WebSocket upgrades are not allowed`), making headless HTTP probes + standalone `gcloud run services proxy` necessary for interactive Streamlit testing.

---

## 12. Future Improvements

- **Materialize `v_vip_margin_disruption_evar` in BigQuery:** Execute [`sql/01_bq_margin_disruption_enrichment.sql`](../sql/01_bq_margin_disruption_enrichment.sql) against `gdp-event-nbamwt.auraretail_ds` and attach `mcp_extension/tools_extension.template.yaml` into Project 5's MCP Toolbox server.
- **Per-SKU Live COGS & Webhook Telemetry:** Replace synthetic category margin priors with live ERP landed-cost tables and stream carrier/weather delay events into Pub/Sub + BigLake Iceberg.

---

## 13. Conclusion

AuraRetail demonstrates how five specialized Google Cloud engines — BigQuery, Knowledge Catalog, BigLake Iceberg, AlloyDB PG 18, and Google ADK with MCP Toolbox — can operate cohesively without sacrificing unit economics or security posture. By coupling Private-IP federation with deterministic margin/disruption gates and automated cross-layer drift checks, the **AuraRetail Drift-FinOps Guard** skill turns an interactive multi-agent demo into an auditable, cost-aware enterprise pattern.

---

## 14. Explore the Project

- **Public GitHub Repository:** https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App
- **Reusable Agent Skill:** [Open SKILL.md](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App/blob/main/.agents/skills/auraretail-drift-finops-guard/SKILL.md) (source path: `.agents/skills/auraretail-drift-finops-guard/SKILL.md`)

*This article is a publication draft. It has not yet been published on Medium.*

### Reproduce Locally (`0` Cloud Cost, Zero Writes)

```powershell
git clone https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App.git
cd AuraRetail-Multi-Agent-Data-App
python -m pip install -r requirements.txt

python data/generate_extension_datasets.py --output-dir data --seed 2026
python scripts/generate_architecture_svg.py
python scripts/run_extension_demo.py
python -m unittest discover -s tests -v
```

### License & Attribution
Apache 2.0 License. Built as an original SkillVille Season 17 extension on top of Abirami Sukumaran's open-source `project-01`–`project-05` AuraRetail labs. This article reflects an independent engineering implementation and is not sponsored by or affiliated with Google Cloud.
