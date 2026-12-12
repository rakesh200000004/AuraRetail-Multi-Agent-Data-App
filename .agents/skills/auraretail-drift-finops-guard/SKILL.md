---
name: auraretail-drift-finops-guard
description: Guides safe FinOps unit-margin evaluation, fallback-hub disruption gating, and cross-layer architecture drift auditing across the five-project AuraRetail Google Cloud stack (BigQuery, Knowledge Catalog, BigLake Iceberg, AlloyDB PG 18, ADK/MCP) for SkillVille Season 17.
---

# AuraRetail Drift & FinOps Guard Skill

## Purpose & Scope

Prevent unprofitable checkout rescues, cascading reroutes into already-disrupted fallback hubs, and silent cross-layer configuration drift across the five-project AuraRetail stack (`Project01`–`Project05`) without touching write-gated operational tables.

1. **FinOps Unit-Margin Guard (`FIN-POL-2026-04`):** Require `net_rescue_benefit_usd = gross_margin_usd - reroute_execution_cost_usd >= $25.00` on Tier 1 Enterprise VIP carts (`cust_tier_cd = 1`) before recommending `alloydb_trigger_vip_reroute`.
2. **Fallback Hub Disruption Gate:** Block automatic reroutes (`BLOCK_FALLBACK_DISRUPTED`) whenever `fallback_warehouse_id` has `composite_disruption_score >= 0.60`.
3. **Cross-Layer Drift Sentinel:** Verify legacy project ID references, OKF v0.3 Knowledge Catalog integrity, Iceberg `FULL OUTER JOIN` `COALESCE` arithmetic safety, Private AlloyDB PSA ↔ Project 5 `ipType="private"` + Direct VPC Egress + `--no-allow-unauthenticated` parity, IAM `--condition=None`, and single-write-tool MCP isolation.

## Inputs & Outputs

- **Inputs:** Synthetic margin/cost and weather/customs feeds, plus read-only upstream workspace configurations and cart evaluation data.
- **Outputs:** A 40-cart decision ledger, cross-layer invariant audit, and read-only FinOps explainability brief.

## Safety Boundaries (Mandatory)

- **NEVER invoke** `alloydb_trigger_vip_reroute` or `public.trigger_vip_priority_reroute` automatically from this skill.
- The extension's MCP tools must remain read-only (`readOnlyHint: true`).
- **NEVER commit `.env`** or print secrets, passwords, API keys, or private account details.
- Follow [scoring_methodology.md](references/scoring_methodology.md) for precedence and threshold calculations.
- Treat `APPROVE_REROUTE` as a recommendation for a separate human approval step, not permission to execute a write.

## Reusable Workflow

1. Generate deterministic synthetic feeds and the architecture diagram:
   ```powershell
   python data/generate_extension_datasets.py --output-dir data --seed 2026
   python scripts/generate_architecture_svg.py
   ```
2. Run the offline decision evaluation and drift audit:
   ```powershell
   python scripts/run_extension_demo.py
   ```
3. Inspect the cross-layer audit and require every expected invariant to report PASS.
4. Run the regression suite:
   ```powershell
   python -m unittest discover -s tests -v
   ```
5. Treat cloud integration SQL as optional and unexecuted unless separately reviewed and explicitly approved.
