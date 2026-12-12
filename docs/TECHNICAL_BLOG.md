# Building Safer Agentic Retail Systems: AuraRetail's Margin-Aware Disruption Guard

*How a five-project retail data platform gained deterministic financial checks, fallback-hub disruption gates, and cross-layer drift validation.*

**Series:** Code Vipassana — SkillVille Season 17  
**Suggested Medium tags:** Google Cloud, Data Engineering, AI Agents, AlloyDB, Multi-Agent Systems

> **In brief:** AuraRetail connects retail analytics, semantic governance, a BigLake Apache Iceberg lakehouse, AlloyDB for PostgreSQL 18, and a Google ADK + MCP Toolbox application. This extension adds a deterministic decision-support layer that evaluates the economics of a proposed checkout rescue, checks the proposed fallback hub for disruption, and audits integration contracts across the five-project workspace. In the supplied seeded 40-cart evidence, 10 proposals met the approval rules with **+$5,894.18** in aggregate net rescue benefit, while **16** proposed reroutes were blocked because their fallback hubs were disrupted. These are synthetic benchmark results—not live customer or carrier outcomes.

<!-- MEDIUM EDITORIAL INSERTION: Upload the supplied AuraRetail dashboard screenshot here, directly after this introduction. Suggested image alt text: "AuraRetail dashboard showing VIP checkout risk metrics, regional exposure chart, order table, unified Google Cloud stack and AI operations copilot." Suggested caption: "The AuraRetail application brings VIP checkout risk, regional exposure, supply-chain bottlenecks and AI-assisted investigation into one workspace. This screenshot illustrates the application interface; it is not the 40-cart benchmark evidence." -->

---

## The problem: a connected stack can still make a bad decision

A retail checkout rescue is not automatically a good rescue.

A high-value cart may be at risk because of a stockout, a carrier service-level warning, or disruption at its assigned warehouse. Moving the order to another hub and upgrading its carrier can protect the customer experience—but the extra fulfillment cost can also exceed the order's gross margin.

There is a second risk: the destination hub may be disrupted too. A reroute that ignores weather or customs congestion at the fallback location can move an order from one service problem into another.

Finally, the decision depends on several connected systems. BigQuery analytics, semantic metadata, Iceberg tables, AlloyDB configuration, Cloud Run security, and MCP tool definitions can each look valid in isolation while disagreeing at their integration boundaries.

AuraRetail addresses these concerns with an additive guardrail layer. It does not replace the five foundation projects, and it does not execute checkout mutations.

## The foundation: five projects, one data-to-agent journey

The SkillVille Season 17 AuraRetail foundation connects five layers:

1. **BigQuery analytics:** customer, order, support, and web-event data feed churn and regional revenue views.
2. **Knowledge Catalog semantics:** structured context and governance metadata provide meaning and policy context for the data.
3. **BigLake Apache Iceberg:** lakehouse tables support ingestion, schema evolution, and time-travel analysis.
4. **AlloyDB for PostgreSQL 18:** operational data and federated lakehouse surfaces converge in checkout guard views.
5. **Google ADK and MCP Toolbox:** a multi-agent application exposes governed data tools through an authenticated Cloud Run command center.

The original extension lives in [AuraRetail-Multi-Agent-Data-App](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App). Its architecture diagram is available in the repository as [SVG](images/extension_architecture.svg) and [PNG](images/extension_architecture.png).

![AuraRetail architecture: five foundation projects feeding the margin-aware disruption guard, cross-layer Drift Sentinel and read-only explainability copilot](images/extension_architecture.svg)

*Figure 1. The five-project AuraRetail foundation and the additive, read-only margin/disruption and drift-validation extension.*

The important design choice is separation of responsibilities: the foundation provides data and application capabilities; the extension evaluates decision quality and checks integration assumptions.

## The extension: three complementary safeguards

### 1. Margin-aware rescue evaluation

The decision engine estimates the financial value of a proposed rescue using:

`gross_margin_usd = cart_total_usd × gross_margin_pct`

`reroute_execution_cost_usd = hub_switch_cost_usd + carrier_upgrade_cost_usd`

`net_rescue_benefit_usd = gross_margin_usd - reroute_execution_cost_usd`

For a Tier 1 Enterprise VIP cart, the approval recommendation requires a net rescue benefit of at least **$25.00**. This avoids treating gross cart value as though it were profit.

The included margin catalog is a deterministic synthetic benchmark with regional/category margin assumptions and estimated reroute costs. It is not a live ERP source, and its category-level margins should not be mistaken for SKU-level landed costs.

### 2. Fallback-hub disruption gate

The extension calculates a composite disruption score:

`composite_disruption_score = 0.55 × weather_severity + 0.45 × customs_congestion`

A proposed fallback hub is blocked when its score is **0.60 or higher**. The engine evaluates the fallback location—not only the currently assigned hub—so it can avoid recommending a transfer into another critically disrupted location.

The carrier/weather feed is also synthetic. It provides repeatable test scenarios, not live carrier telemetry or a real-time operational signal.

### 3. Cross-layer Drift Sentinel

The Drift Sentinel statically checks integration contracts across the five upstream project workspaces. Its six checks cover:

- legacy project ID references;
- Project 2 Knowledge Catalog / OKF bundle structure and link resolution;
- null-safe `COALESCE` handling in Project 3 Iceberg time-travel delta SQL;
- Project 4 private AlloyDB networking and Project 5 connection/authentication parity;
- isolation of the single operational MCP write tool from read-only tools;
- IAM policy-binding condition handling.

These checks are useful because cross-project failures often arise from mismatched assumptions rather than a single component failing on its own.

The audit is a local workspace inspection. It does not deploy infrastructure or modify cloud state.

![Six Drift Sentinel checks covering project identity, Knowledge Catalog links, Iceberg SQL, AlloyDB and MCP parity, tool isolation, and IAM conditions](images/drift-sentinel-checks.svg)

*Figure 2. The Drift Sentinel's six static contract checks. These inspect local workspace files; they do not prove live cloud health.*

## Decision precedence matters

The engine applies a defined order rather than treating each rule as an independent score. The documented precedence is:

1. `ALREADY_RESCUED` — the cart is no longer in `CHECKOUT_OPEN`.
2. `PROCEED_NORMAL` — the carrier is compliant and assigned-hub disruption is below the configured trigger.
3. `BLOCK_FALLBACK_DISRUPTED` — the fallback-hub score is at least `0.60`.
4. `ESCALATE_LOW_MARGIN` — the cart is not Tier 1 or net rescue benefit is below `$25.00`.
5. `APPROVE_REROUTE` — the remaining eligible cases; this is an advisory recommendation only.

This order makes the system's behavior inspectable. For example, a cart that is no longer open should not be reconsidered for a new rescue, and a healthy financial calculation does not override a critically disrupted fallback hub.

![AuraRetail decision precedence flow showing the five ordered checks and advisory outcomes](images/decision-precedence.svg)

*Figure 3. The decision engine applies these checks in order. Approval is an advisory outcome, not an automated checkout action.*

The exact formulas and precedence are documented in the repository's [scoring methodology](../.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md).

## What the supplied 40-cart benchmark shows

The repository includes historical evidence for a seeded 40-cart evaluation:

| Decision outcome | Carts |
|---|---:|
| `APPROVE_REROUTE` | 10 |
| `BLOCK_FALLBACK_DISRUPTED` | 16 |
| `ESCALATE_LOW_MARGIN` | 6 |
| `PROCEED_NORMAL` | 8 |
| **Total** | **40** |

For the 10 approved proposals, the supplied report records:

| Financial measure | Supplied result |
|---|---:|
| Gross margin | $6,664.58 |
| Reroute execution costs | $770.40 |
| **Net rescue benefit** | **+$5,894.18** |

The supplied evidence also reports **$18,305.15** in total margin-adjusted EVaR. These figures describe the deterministic synthetic benchmark and its configured assumptions. They are not realized savings, production forecasts, or guarantees of future performance.

![Bar chart of seeded 40-cart decision outcomes and approved-proposal financial totals](images/benchmark-40-cart.svg)

*Figure 4. Historical synthetic benchmark outcomes and the approved proposals' gross margin, reroute cost, and net benefit. Values are from the supplied evidence, not live operational telemetry.*

Two representative cases illustrate the safeguards:

- **Approved proposal:** one Enterprise VIP electronics cart had an estimated gross margin of $761.90 and reroute cost of $94.40, giving a net rescue benefit of $667.50. Its proposed fallback hub had a low disruption score in the supplied scenario.
- **Blocked proposal:** an APAC VIP cart had a disrupted assigned hub, but its fallback hub also exceeded the disruption threshold. The engine blocked the proposed reroute rather than shifting the problem elsewhere.

The key result is not simply the number of approvals. It is that the engine distinguishes financially eligible proposals from operationally unsafe destinations.

## Safety and explainability by design

The extension is decision support, not an autonomous checkout operator.

- The decision engine returns explainable outcomes; it does not update operational cart rows.
- The extension MCP template defines three read-only tools marked with `readOnlyHint: true`.
- The explainability component produces a read-only brief.
- The operational reroute procedure is not invoked by the extension workflow.
- The optional BigQuery enrichment SQL and live MCP attachment are future integration work, not part of the offline quickstart.

The five-project foundation includes an operational action tool, but the extension's own checks and demonstrations do not call it. Keeping the proposal and the execution authority separate is an important safety boundary.

## Validation: what was checked, and what was not

The repository's supplied evidence records:

- **6/6** Drift Sentinel checks passing in the historical full-workspace audit;
- **11/11** tests passing in a historical full-workspace run;
- **7/7** tests passing in a separate archive-only review.

The standalone repository does not include the sibling Project 1–5 workspaces. As a result, the full 40-cart integration demo and the full cross-layer audit cannot be freshly reproduced from this repository alone. The historical figures above are clearly distinguished from the archive-only review; they should not be described as a fresh run on a clean clone.

This distinction is part of reproducibility, not a footnote. A useful engineering report should say which checks ran, what inputs they used, and which prerequisites were missing.

## Reproducing the standalone checks

The extension's synthetic data generation and archive-level tests can be explored locally without Google Cloud credentials.

```bash
git clone https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App.git
cd AuraRetail-Multi-Agent-Data-App

python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1

python -m pip install -r requirements.txt
python data/generate_extension_datasets.py --output-dir data --seed 2026
python -m unittest discover -s tests -v
```

The full integration runner is:

```bash
python scripts/run_extension_demo.py
```

Run it only when the required sibling Project 1–5 workspace directories and expected source files are present in the documented workspace layout. Without those prerequisites, the full demo is blocked; use the supplied evidence files for a read-only review instead. Local commands may regenerate tracked data or evidence, so check `git status --short` before and after running them.

For implementation details, see the [README quickstart](../README.md), [architecture guide](ARCHITECTURE.md), and [reusable Agent Skill](../.agents/skills/auraretail-drift-finops-guard/SKILL.md).

## Engineering lessons

Three lessons stand out from this work:

1. **Optimize for net value, not headline value.** A large order does not guarantee a profitable intervention. Include the incremental cost of the proposed action.
2. **Evaluate the destination as well as the source.** A fallback plan is only useful if the fallback location is viable.
3. **Test contracts between systems.** Private networking, authentication, SQL null handling, semantic metadata, and tool permissions need to agree across project boundaries.
4. **Make evidence scope explicit.** Historical full-workspace results, archive-only tests, and fresh local runs are different kinds of evidence and should be reported separately.

## Conclusion

AuraRetail demonstrates a practical pattern for agentic data applications: combine rich analytics and multi-agent interfaces with deterministic, inspectable guardrails around economics, disruption, and integration contracts.

The extension does not claim that an agent should make every operational decision. Instead, it adds a transparent evaluation layer that can explain why a proposed intervention should proceed, be blocked, or be escalated—and keeps operational execution outside the extension's authority.

---

## Explore the project

- **Repository:** [AuraRetail-Multi-Agent-Data-App](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App)
- **Agent Skill:** [auraretail-drift-finops-guard/SKILL.md](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App/blob/main/.agents/skills/auraretail-drift-finops-guard/SKILL.md)
- **Architecture:** [docs/ARCHITECTURE.md](ARCHITECTURE.md)
- **Scoring methodology:** [scoring_methodology.md](../.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md)

*Publication status: this is a repository article draft. It has not been published on Medium.*

**License and attribution:** The extension is licensed under Apache 2.0 and builds on the AuraRetail SkillVille Season 17 project series. It is an independent extension and is not affiliated with or endorsed by Google Cloud.
