-- =============================================================================
-- SkillVille Original Extension — BigQuery Margin & Disruption Enrichment View
-- Dependencies:
--   - Project 1: `{{PROJECT_ID}}.{{BQ_DATASET}}.v_customer_churn_features`
--   - Project 3: `{{PROJECT_ID}}.{{BQ_DATASET}}.v_vip_fulfillment_risk`
--   - Extension CSV tables (optional BQ load):
--       `{{PROJECT_ID}}.{{BQ_DATASET}}.ext_sku_margin_cost_catalog`
--       `{{PROJECT_ID}}.{{BQ_DATASET}}.ext_carrier_weather_disruption_feed`
-- Guardrails preserved:
--   - Revenue figures filtered downstream by Project 3 net-revenue logic
--   - Read-only analytical view (never mutates operational AlloyDB state)
-- =============================================================================

CREATE OR REPLACE VIEW `{{PROJECT_ID}}.{{BQ_DATASET}}.v_vip_margin_disruption_evar` AS
WITH latest_disruption AS (
  SELECT
    warehouse_id,
    region,
    weather_severity_index,
    customs_congestion_index,
    composite_disruption_score,
    expected_extra_delay_hours,
    advisory_level
  FROM `{{PROJECT_ID}}.{{BQ_DATASET}}.ext_carrier_weather_disruption_feed`
  QUALIFY ROW_NUMBER() OVER (PARTITION BY warehouse_id ORDER BY observed_at_utc DESC) = 1
)
SELECT
  r.customer_id,
  r.order_id,
  r.region,
  r.product_category,
  r.warehouse_id AS assigned_warehouse_id,
  r.carrier_id AS assigned_carrier_id,
  ROUND(r.net_amount_usd, 2) AS net_amount_usd,
  m.gross_margin_pct,
  ROUND(r.net_amount_usd * m.gross_margin_pct, 2) AS gross_margin_usd,
  ROUND(m.hub_switch_cost_usd + m.carrier_upgrade_cost_usd, 2) AS estimated_reroute_cost_usd,
  ROUND((r.net_amount_usd * m.gross_margin_pct) - (m.hub_switch_cost_usd + m.carrier_upgrade_cost_usd), 2) AS net_rescue_benefit_usd,
  COALESCE(d.composite_disruption_score, 0.0) AS hub_disruption_score,
  COALESCE(d.advisory_level, 'NORMAL') AS hub_advisory_level,
  c.churned AS historical_churn_flag,
  CASE
    WHEN COALESCE(d.composite_disruption_score, 0.0) >= 0.60 THEN 'HIGH_DISRUPTION_HOLD'
    WHEN ((r.net_amount_usd * m.gross_margin_pct) - (m.hub_switch_cost_usd + m.carrier_upgrade_cost_usd)) >= 25.0 THEN 'POSITIVE_NET_MARGIN'
    ELSE 'LOW_MARGIN_ESCALATE'
  END AS finops_guard_tier
FROM `{{PROJECT_ID}}.{{BQ_DATASET}}.v_vip_fulfillment_risk` AS r
LEFT JOIN `{{PROJECT_ID}}.{{BQ_DATASET}}.v_customer_churn_features` AS c
  ON r.customer_id = c.customer_id
LEFT JOIN `{{PROJECT_ID}}.{{BQ_DATASET}}.ext_sku_margin_cost_catalog` AS m
  ON r.region = m.region
 AND r.product_category = m.product_category
LEFT JOIN latest_disruption AS d
  ON r.warehouse_id = d.warehouse_id;

