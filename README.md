\# 🌍 TruthGrid — AI vs. The Misinformation Supply Chain



TruthGrid is an AI-powered system that maps the entire lifecycle of misinformation:

where it's born, how it mutates, which platforms amplify it, and who it targets.



\## Features

\- \*\*Origin Detection\*\* — identify where a false claim first appeared

\- \*\*Mutation Tracker\*\* — how the claim changed as it spread

\- \*\*Spread Graph\*\* — which accounts/platforms gave it the most reach

\- \*\*Vulnerability Score\*\* — which demographic/region was most targeted

\- \*\*Counter-narrative Generator\*\* — auto-draft a factual rebuttal



\## Tech Stack

\- NLP: spaCy, HuggingFace Transformers, Sentence-BERT

\- Graph: NetworkX, PyVis

\- Dashboard: Streamlit, Plotly

\- Data: GDELT, Reddit API



\## Setup

```bash

python -m venv CSUAI

CSUAI\\Scripts\\activate

pip install -r requirements.txt

python -m spacy download en\_core\_web\_sm

```



\## Run

```bash

streamlit run src/dashboard/app.py

```

