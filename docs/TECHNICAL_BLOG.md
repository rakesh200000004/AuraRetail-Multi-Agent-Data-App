# Building AuraRetail: An Agentic Retail Data Platform with Google Cloud, AlloyDB and Multi-Agent AI

*An engineering case study on connecting retail analytics, governed context, an Iceberg lakehouse, operational PostgreSQL, and a safety-focused agentic command center.*

## Executive summary

AuraRetail brings five Google Cloud project layers into one retail data-to-decision workflow: BigQuery analytics, Knowledge Catalog governance, BigLake Apache Iceberg, AlloyDB for PostgreSQL 18, and a Google ADK/MCP application on authenticated Cloud Run. A separate offline extension adds deterministic margin-aware checkout-rescue recommendations, fallback-hub disruption gating, and cross-layer drift checks.

The extension's supplied evidence records 40 evaluated carts, $5,894.18 in approved net rescue benefit, and six of six drift checks passing. The release archive review independently reran seven archive-only tests successfully. The full 11-test suite and 40-cart integration demo could not be freshly rerun from the extension archive alone because the sibling Projects 1–5 workspace files are not included. The 11/11 result and 40-cart metrics are therefore identified as historical supplied evidence, not a fresh rerun.

## The engineering problem

A retail checkout rescue can be operationally successful but economically harmful. Gross cart value alone does not reveal whether an expedited transfer and carrier upgrade consume more than the order's gross margin. A second risk appears when a reroute sends orders into a fallback hub already affected by weather or customs congestion. Finally, a multi-service architecture can drift: a private database may be paired with a public network setting, an authenticated Cloud Run service may be accidentally exposed, or a time-travel comparison may mishandle missing rows.

AuraRetail addresses these concerns by separating data foundations, operational serving, agent orchestration, and deterministic guardrails.

## Five layers from data to agents

### 1. BigQuery analytics

Retail customer, order, support-ticket, and web-event tables support churn features and regional revenue views. The supplied project evidence records a 5,000-row customer feature view and a 1,415-row daily regional revenue view.

### 2. Knowledge Catalog governance

The semantic layer publishes Open Knowledge Format context entries and links analytical assets to concepts, policies, documents, and agents. DataScan results provide an additional data-quality signal for downstream reasoning.

### 3. BigLake Apache Iceberg

Managed Spark jobs materialize fulfillment data as Iceberg tables and evolve the schema. BigQuery time-travel queries compare snapshots to identify changes in fulfillment risk. Null-safe arithmetic is important when records appear in only one snapshot.

### 4. AlloyDB for PostgreSQL 18

AlloyDB converges federated BigQuery data, synchronized operational mirrors, and Iceberg-backed data into checkout-oriented views. The documented environment uses private networking. The live checkout guard is advisory until a separately authorized operator action is taken.

### 5. Multi-agent command center

Google ADK specialists use MCP Toolbox tools to access the underlying data services. The Streamlit command center runs on Cloud Run with IAM authentication and private network connectivity. The architecture keeps operational write capabilities separate from read-oriented analysis.

## The original extension: Drift & FinOps Guard

The extension adds a deterministic decision engine with three core ideas.

**Unit-margin guard.** Net rescue benefit is calculated as gross margin minus reroute execution cost. Tier 1 VIP approval recommendations require at least $25.00 net benefit.

**Fallback disruption gate.** The composite hub score is calculated as 55% weather severity plus 45% customs congestion. A fallback hub at or above 0.60 blocks an automatic reroute recommendation.

**Cross-layer drift checks.** The Drift Sentinel validates architecture and security contracts spanning legacy project references, Knowledge Catalog integrity, Iceberg time-travel arithmetic, private networking parity, Cloud Run authentication/IAM handling, and MCP write-tool isolation.

The output is a recommendation ledger and explainability report. The extension does not execute operational cart mutations. Its MCP extension tools are marked read-only.

## Reproducibility

The extension includes deterministic synthetic input feeds, a decision engine, a drift sentinel, example inputs/outputs, SQL for an optional future enrichment view, and unit tests. From the extension directory:

```bash
python data/generate_extension_datasets.py --output-dir data --seed 2026
python scripts/generate_architecture_svg.py
python scripts/run_extension_demo.py
python -m unittest discover -s tests -v
```

The optional BigQuery enrichment view is not deployed by these commands. The full integration checks require the sibling Projects 1–5 workspace, which is not bundled in the extension-only archive.

## Results and evidence discipline

The supplied extension evidence records:
- 40 carts evaluated.
- $5,894.18 approved net rescue benefit.
- Six of six cross-layer drift checks passing.
- An earlier full-workspace test run of 11/11.

During the release review, seven tests that could run from the uploaded extension archive passed. The full 11-test suite and 40-cart integration demo were not freshly rerun because required upstream project files were absent. This distinction matters: reproducibility claims should describe what was run in the current environment and what is preserved as historical evidence.

## Security and operational boundaries

The Cloud Run command center remains IAM-authenticated. The AlloyDB deployment remains private-IP-only. The extension is read-only and does not call the cart-rescue mutation procedure. Optional SQL deployment and cloud cleanup are separate operational actions and are not part of publication.

## Conclusion

AuraRetail demonstrates that an agentic data application needs more than tool connectivity. It needs governed context, reliable analytical/operational integration, economic decision rules, disruption-aware fallbacks, and explicit security contracts. By keeping the extension deterministic and read-only, the project makes its recommendations inspectable before any real operational action is considered.

**Project repository:** https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App
