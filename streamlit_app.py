from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from models.clause_detector import analyze_contract
from utils.text_loader import load_text_from_upload

st.set_page_config(page_title="AI Contract Risk Analyzer", layout="wide")
st.title("AI Contract Risk Analyzer")
st.caption("Starter portfolio app for explainable contract clause review.")

sample_path = Path(__file__).resolve().parents[1] / "data" / "sample_contract.txt"
sample_text = sample_path.read_text(encoding="utf-8")

with st.sidebar:
    st.header("Inputs")
    uploaded = st.file_uploader("Upload a .txt or .md contract", type=["txt", "md"])
    use_sample = st.checkbox("Use bundled sample contract", value=uploaded is None)

text = ""
if uploaded is not None:
    text = load_text_from_upload(uploaded)
elif use_sample:
    text = sample_text

contract_text = st.text_area("Contract text", value=text, height=360)

if st.button("Analyze contract", type="primary"):
    result = analyze_contract(contract_text)

    col1, col2, col3 = st.columns(3)
    col1.metric("Clauses flagged", len(result["findings"]))
    col2.metric("Aggregate risk score", result["aggregate_risk_score"])
    col3.metric("Highest risk level", result["highest_risk_level"])

    st.subheader("Findings")
    if result["findings"]:
        df = pd.DataFrame(result["findings"])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.success("No targeted clauses were detected with the current rule set.")

    st.subheader("JSON output")
    st.code(json.dumps(result, indent=2), language="json")
else:
    st.info("Load sample text or paste a contract excerpt, then click Analyze contract.")
