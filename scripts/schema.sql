-- Works on SQLite and Postgres.

CREATE TABLE IF NOT EXISTS customers (
  account_id             TEXT PRIMARY KEY,
  account_name           TEXT,
  gtm_motion             TEXT,
  commit_month           TEXT,
  acv_committed          NUMERIC,
  arr_after_onboarding   NUMERIC,
  arr_current            NUMERIC,
  expansion_arr          NUMERIC,
  expansion_type         TEXT,
  churned                TEXT,
  churn_month            TEXT,
  churn_type             TEXT,
  months_to_first_impact NUMERIC,
  impact_achieved        TEXT,
  industry               TEXT,
  employee_count         INTEGER,
  country                TEXT,
  tech_stack             TEXT,
  pain                   TEXT,
  impact_promised        TEXT,
  trigger_event          TEXT,
  champion_role          TEXT,
  economic_buyer_role    TEXT,
  loss_or_churn_reason   TEXT
);

CREATE TABLE IF NOT EXISTS lost_deals (
  deal_id         TEXT PRIMARY KEY,
  account_name    TEXT,
  gtm_motion      TEXT,
  industry        TEXT,
  employee_count  INTEGER,
  country         TEXT,
  lost_month      TEXT,
  stage_lost      TEXT,
  loss_reason     TEXT
);

CREATE TABLE IF NOT EXISTS market (
  company_id      TEXT PRIMARY KEY,
  name            TEXT,
  website         TEXT,
  country         TEXT,
  city            TEXT,
  industry        TEXT,
  industry_code   TEXT,
  employee_count  INTEGER,
  revenue_eur     NUMERIC,
  signals         TEXT,
  crm_status      TEXT,
  source          TEXT
);

CREATE TABLE IF NOT EXISTS connections (
  owner           TEXT,
  first_name      TEXT,
  last_name       TEXT,
  url             TEXT,
  email_address   TEXT,
  company         TEXT,
  position        TEXT,
  connected_on    TEXT
);
