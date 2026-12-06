# GrowthIntel AI — v0.1
A portfolio prototype for marketing and revenue operations decision support. Uses synthetic data by default. No AI API or live CRM integration yet.

## Run locally (Windows)
Install Python 3.12, extract the project, open a terminal in this folder and run:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

## Data
Use demo.csv as a template. One or more aggregated rows per channel, same currency and reporting cohort. Pipeline is attributed opportunity value; revenue is attributed closed-won revenue. Do not upload confidential or personal data to a public demo. Ratios with zero denominators are undefined. Forecasts are scenarios, not predictions. Recommendations are rules, not generative AI.

## Publish
Create a GitHub repository, upload these files, then connect the repository to Streamlit Community Cloud and select app.py. Review code and data before making public.

## Roadmap
Lead scoring, richer attribution, budget scenarios, AI advisor, authorized CRM integrations.
