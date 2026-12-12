# Architecture — AuraRetail Margin-Aware Disruption Guard

## Design motivation

The five AuraRetail labs progress from BigQuery analytics to Knowledge Catalog governance, BigLake Iceberg, AlloyDB PostgreSQL 18, and a Google ADK/MCP command center. The extension addresses two gaps:

1. **Unit economics and fallback contagion:** a reroute should account for gross margin and expedited costs, and should not move an order into a fallback hub that is already disrupted.
2. **Cross-layer contract drift:** private AlloyDB networking, MCP Toolbox configuration, Cloud Run authentication, Iceberg time-travel SQL, and catalog links must remain consistent.

## Logical flow

```mermaid
flowchart TB
  P1["Project 1: BigQuery"] --> DEC["Margin & disruption decision engine"]
  P2["Project 2: Knowledge Catalog"] --> DRIFT["Cross-layer Drift Sentinel"]
  P3["Project 3: BigLake Iceberg"] --> DEC
  P4["Project 4: AlloyDB PG 18"] --> DEC
  P5["Project 5: ADK + MCP + Cloud Run"] --> DRIFT
  DATA["Synthetic margin + weather/customs feeds"] --> DEC
  DEC --> EXPLAIN["Read-only explainability"]
  DRIFT --> EXPLAIN
  EXPLAIN -. "human-reviewed recommendation only" .-> P5
```

## Guardrail guarantees

- The decision engine is deterministic and uses a defined precedence order.
- Fallback disruption at or above 0.60 blocks the proposed reroute.
- Net rescue benefit below $25 or a non-Tier-1 cart is escalated.
- The extension's MCP tools are configured as read-only.
- No operational cart mutation is performed by the offline evaluation workflow.

## Evidence interpretation

The supplied project evidence records historical results for the integrated Projects 1–5 workspace. The extension archive-only review independently passed 7 tests; the full 11-test suite and 40-cart integration demo require sibling workspace files and were not freshly rerun from the extension archive alone.
