# GrowthIntel AI — v0.4
Portfolio prototype for revenue operations and marketing decision support. Synthetic data by default; optional generative AI; no live CRM integration.

## Run
Python 3.12 recommended. Install `pip install -r requirements.txt` and run `streamlit run app.py`. For Streamlit Community Cloud use main branch and app.py.

## Features
Executive dashboard, ordered funnel and conversion rates, channel analytics, CSV uploads and filters, revenue forecast and goal calculator, channel budget scenarios, downloadable summaries and CSV reports.

## Methodology
Use aggregate channel data with consistent currency, attribution and cohorts. Revenue/spend is not profit ROI. Marketing cost per customer excludes sales costs. Zero denominators are undefined. Forecasts and allocation scenarios assume constant average efficiency and are not predictions or optimized allocations. Never upload confidential or personal data to the public demo.

## v0.3 additions
Pipeline stage diagnostics, conversion improvement scenarios, channel scorecards, configurable performance alerts and grouped channel charts. Lead scoring remains planned because aggregate channel data does not contain individual leads.

## Roadmap
Lead scoring, authorized CRM integrations and further testing.

## v0.4 additions
Optional AI Growth Advisor using OpenAI Responses API. Visitors supply their own API key to avoid exposing owner-funded API access on the public app. Only synthetic demo metrics are sent, after explicit consent. Never enter confidential information. API billing and model access are separate. Default model is gpt-6.2-astra; override with GROWTHINTEL_MODEL environment variable if needed. Tied lowest conversion stages are now reported. AI output is advisory and requires verification.
