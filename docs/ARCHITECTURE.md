# AuraRetail Architecture

AuraRetail is organized as five cooperating project layers plus an offline safety extension.

## Data-to-agent flow

1. **BigQuery analytics (Project 1):** retail customer, order, support, and web-event data feed churn and regional revenue views.
2. **Knowledge Catalog governance (Project 2):** OKF context entries and DataScans provide semantic context and data-quality metadata.
3. **BigLake Apache Iceberg (Project 3):** managed Spark ingestion and schema evolution create Iceberg fulfillment tables; BigQuery time-travel queries compare snapshots.
4. **AlloyDB for PostgreSQL 18 (Project 4):** federated BigQuery access, synchronized operational mirrors, and Iceberg/columnar access support a unified checkout guard view. The cluster is private-IP-only.
5. **Google ADK + MCP Toolbox on Cloud Run (Project 5):** an authenticated Streamlit command center coordinates specialist agents through MCP tools. Cloud Run remains IAM-authenticated.

## Offline extension

The SkillVille extension adds three advisory components:

- **Margin/disruption decision engine:** computes net rescue benefit and evaluates fallback-hub disruption before producing a recommendation.
- **Cross-layer Drift Sentinel:** checks six architecture/security invariants across the five project layers.
- **Explainability Agent Skill:** documents decision precedence, thresholds, and safe reusable workflows.

## Safety and deployment boundaries

- Extension evaluation is deterministic and offline; it is not a deployment.
- Extension MCP tools are marked read-only.
- The operational cart mutation procedure is not automatically invoked.
- Optional BigQuery extension SQL is not represented as deployed.
- Do not expose the Cloud Run service publicly or run cleanup scripts without separate authorization.

See the [reusable Agent Skill](../.agents/skills/auraretail-drift-finops-guard/SKILL.md) and [scoring methodology](../.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md).
