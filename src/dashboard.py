"""Streamlit monitoring dashboard for anomaly detection."""
import streamlit as st
st.set_page_config(page_title="Anomaly Monitor", page_icon="🚨", layout="wide")
st.title("🚨 Account Attrition Anomaly Monitor")
st.markdown("Flagged accounts showing abnormal transaction patterns indicating potential attrition risk.")
st.info("Run `python src/detect_anomalies.py` first, then load results here.")
