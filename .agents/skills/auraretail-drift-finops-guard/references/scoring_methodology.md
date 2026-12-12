# Scoring & Decision Methodology

## 1. Net Rescue Benefit

For a checkout cart with total value T, region r, and product category k:

- Gross margin = T × regional/category gross-margin rate
- Reroute cost = hub-switch cost + carrier-upgrade cost
- Net rescue benefit = gross margin − reroute cost

## 2. Composite Hub Disruption Score

For each fulfillment hub at time t:

`D = 0.55 × weather_severity + 0.45 × customs_congestion`

- `NORMAL`: D < 0.35
- `MODERATE_WATCH`: 0.35 ≤ D < 0.60
- `CRITICAL_DISRUPTION`: D ≥ 0.60

## 3. Decision Guard Precedence

Evaluate in this exact order:

1. If `cart_status != 'CHECKOUT_OPEN'` → **`ALREADY_RESCUED`**
2. Else if the carrier is compliant (`penalty_tier != 'TIER_1_BREACH_WATCH'`) and assigned-hub D < 0.45 → **`PROCEED_NORMAL`**
3. Else if fallback-hub D ≥ 0.60 → **`BLOCK_FALLBACK_DISRUPTED`**
4. Else if `cust_tier_cd != 1` or net rescue benefit < $25.00 → **`ESCALATE_LOW_MARGIN`**
5. Else → **`APPROVE_REROUTE`**

`APPROVE_REROUTE` is an eligibility recommendation only. Any operational action requires a separate human-controlled approval process.
