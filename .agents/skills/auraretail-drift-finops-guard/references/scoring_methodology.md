# Scoring Methodology

## Financial calculation
`net_rescue_benefit_usd = gross_margin_usd - reroute_execution_cost_usd`

A Tier 1 Enterprise VIP cart is eligible for an approval recommendation only when net rescue benefit is at least **$25.00**.

## Disruption score
`composite_disruption_score = 0.55 * weather_severity + 0.45 * customs_congestion`

A proposed fallback hub is blocked when its composite score is **0.60 or higher**.

## Decision precedence
1. `ALREADY_RESCUED`: cart is no longer in `CHECKOUT_OPEN`.
2. `PROCEED_NORMAL`: carrier is compliant and assigned-hub disruption score is below 0.45.
3. `BLOCK_FALLBACK_DISRUPTED`: fallback-hub disruption score is at least 0.60.
4. `ESCALATE_LOW_MARGIN`: cart is not Tier 1 or net rescue benefit is below $25.00.
5. `APPROVE_REROUTE`: remaining eligible cases; this is a recommendation only.

## Guardrail
This method produces advisory decisions. It must not execute cart mutations or invoke operational reroute procedures.
