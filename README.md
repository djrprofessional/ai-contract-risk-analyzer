# AI Contract Risk Analyzer

**Repository description:** Streamlit app that parses contract text, detects common clause categories, and assigns explainable risk scores.

## Overview
AI Contract Risk Analyzer is a starter legal-tech portfolio project that demonstrates how natural language processing, rule-based scoring, and interactive review workflows can work together in a lightweight contract analysis tool.

The application:
- accepts pasted contract text or uploaded `.txt` / `.md` files
- detects common clause families using transparent pattern logic
- assigns a relative risk score to each finding
- explains *why* a clause was flagged
- summarizes results in a simple Streamlit dashboard

This repository is intentionally designed as a **starter portfolio project**:
- easy to run locally
- easy to customize
- clear enough for a hiring manager to review quickly

## Features
- Clause detection for:
  - indemnification
  - termination
  - limitation of liability
  - exclusivity
  - confidentiality
  - governing law
  - auto-renewal
- Explainable risk scoring
- Risk summary metrics
- Sample contract file included
- Modular Python structure for future ML/NLP upgrades

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Project structure

```text
ai-contract-risk-analyzer/
├── app/
│   └── streamlit_app.py
├── data/
│   └── sample_contract.txt
├── models/
│   └── clause_detector.py
├── utils/
│   └── text_loader.py
├── tests/
│   └── test_detector.py
├── requirements.txt
└── README.md
```

## Notes
This version uses rule-based detection for transparency and speed. Natural next upgrades include:
- embeddings or transformer-based clause classification
- PDF ingestion
- redline comparison
- clause library benchmarking
- export to CSV / JSON

## License
Demo / portfolio use.
