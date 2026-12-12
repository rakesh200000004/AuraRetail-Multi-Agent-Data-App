---
name: auraretail-drift-finops-guard
description: Guides safe FinOps unit-margin evaluation, fallback-hub disruption gating, and cross-layer architecture drift auditing across the five-project AuraRetail Google Cloud stack for SkillVille Season 17.
---

# AuraRetail Drift & FinOps Guard Skill

## Purpose & Scope
Prevent unprofitable checkout rescues, cascading reroutes into already-disrupted fallback hubs, and silent cross-layer configuration drift across the five-project AuraRetail stack (Projects 1–5) without touching write-gated operational tables.

1. **FinOps Unit-Margin Guard (FIN-POL-2026-04):** Require `net_rescue_benefit_usd = gross_margin_usd - reroute_execution_cost_usd >= $25.00` on Tier 1 Enterprise VIP carts (`cust_tier_cd = 1`) before recommending `alloydb_trigger_vip_reroute`.
2. **Fallback Hub Disruption Gate:** Block automatic reroutes (`BLOCK_FALLBACK_DISRUPTED`) whenever `fallback_warehouse_id` has `composite_disruption_score >= 0.60`.
3. **Cross-Layer Drift Sentinel:** Verify no legacy project ID references, OKF v0.3 Knowledge Catalog integrity, Iceberg FULL OUTER JOIN COALESCE arithmetic safety, private AlloyDB networking parity with Project 5, Cloud Run authentication, IAM condition handling, and single-write-tool MCP isolation.

## Inputs & Outputs
- **Inputs:** deterministic synthetic CSV feeds in `data/` and read-only upstream workspace configurations/cart evaluation feed from Projects 1–5.
- **Outputs:** 40-cart evaluation ledger in JSON/CSV, cross-layer drift audit JSON, and a read-only FinOps explainability brief.

## Safety Boundaries (Mandatory)
- **NEVER invoke** `alloydb_trigger_vip_reroute` or `public.trigger_vip_priority_reroute` automatically from this skill. All extension MCP tools are configured with `readOnlyHint: true`.
- **NEVER commit** real `.env` files or print secrets, passwords, API keys, private account details, or customer data.
- Treat every recommendation as advisory. A human operator must separately authorize any operational action.
- Follow [scoring_methodology.md](references/scoring_methodology.md) for precedence and threshold calculations.

## Reusable Workflow
1. Generate deterministic synthetic extension feeds and architecture diagram:
   ```bash
   python data/generate_extension_datasets.py --output-dir data --seed 2026
   python scripts/generate_architecture_svg.py
   ```
2. Run the 40-cart decision engine and cross-layer drift sentinel:
   ```bash
   python scripts/run_extension_demo.py
   ```
3. Inspect `evidence/cross_layer_drift_audit.json`; confirm all six checks pass before considering any operator action.
4. Run automated regression tests:
   ```bash
   python -m unittest discover -s tests -v
   ```
5. Optional future integration: BigQuery enrichment SQL and read-only MCP toolset are not deployed by this workflow. Review and authorize separately before use.
