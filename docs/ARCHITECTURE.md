# Architecture — AuraRetail Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel

## Design Motivation

Across the five base SkillVille labs (`Project01`–`Project05`), AuraRetail progresses from churn analytics in BigQuery (`auraretail_ds`) to semantic governance (`auraretail-churn-context`), zero-copy BigLake Iceberg tables (`auraretail_lakehouse`), sub-millisecond AlloyDB PostgreSQL 18 checkout rescue (`public.trigger_vip_priority_reroute`), and an ADK/MCP Command Center (`auraretail-command-center`).

However, two operational blind spots remain in the baseline workflow:
1. **Unit-Economics & Fallback-Contagion Blindness:** Decisions consider cart gross order value (`cart_total_usd`), stockout flags, and SLA breaches — without subtracting hub-switch + expedited-carrier surcharges from actual category gross margin (`gross_margin_usd`), and without checking whether the *fallback* warehouse is currently suffering weather/customs congestion.
2. **Cross-Layer Contract Drift:** Changes in any layer (for example, changing AlloyDB to Private PSA in Project 4 while leaving `ipType: public` in Project 5, omitting `COALESCE` in Iceberg `FULL OUTER JOIN` audits, or omitting `--no-allow-unauthenticated` on Cloud Run) can silently break integration before runtime.

## Visual Architecture

![Extension Architecture](images/extension_architecture.svg)

```mermaid
flowchart TB
    subgraph Foundation["Official Projects 1-5 (`gdp-event-nbamwt`)"]
        P1["P1: BigQuery Views\n`v_customer_churn_features`\n`v_daily_region_revenue`"]
        P2["P2: Knowledge Catalog\n`auraretail-churn-context`"]
        P3["P3: BigLake Iceberg\n`v_vip_fulfillment_risk`"]
        P4["P4: AlloyDB PG 18 (Private PSA)\n`v_live_vip_checkout_guard`"]
        P5["P5: Cloud Run + MCP Toolbox\n`alloydb_trigger_vip_reroute`"]
    end

    subgraph ExtData["New Non-PII Extension Feeds (`CC0-1.0`)"]
        D1["`sku_margin_cost_catalog.csv`\n(24 rows: margin %, hub/air fees)"]
        D2["`carrier_weather_disruption_feed.csv`\n(24 rows: weather & customs index)"]
    end

    subgraph Extension["SkillVille-Original-Extension (`auraretail-drift-finops-guard`)"]
        MDE["Margin & Disruption Decision Engine\nNet Benefit = Gross Margin - Reroute Cost\nFallback Score Gate (< 0.60)"]
        CDS["Cross-Layer Drift Sentinel\nAudits P1-P5 OKF, SQL, PSA/VPC,\n--no-allow-unauthenticated & IAM"]
        ADK["FinOps Explainability Copilot\n(3 readOnlyHint=true MCP tools;\n0 write tools)"]
    end

    P1 --> MDE
    P3 --> MDE
    P4 --> MDE
    D1 --> MDE
    D2 --> MDE
    P1 & P2 & P3 & P4 & P5 --> CDS
    MDE --> ADK
    CDS --> ADK
    ADK -. "Explainable Human-Approval Brief ONLY" .-> P5
```

## Guardrail Guarantees
- **Read-Only Enforcement:** `mcp_extension/tools_extension.template.yaml` defines 3 strictly read-only MCP tools (`readOnlyHint: true`) under `finops_disruption_guard_toolset`. No write tool is exposed inside the extension.
- **No Blind Cloud Mutation:** All offline checks and decision evaluations run without triggering paid Spark/AlloyDB/Cloud Run workloads or mutating operational cart rows.

