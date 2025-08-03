# app.py

import streamlit as st
from backend.db import get_all_logs, get_all_alerts, mark_alert_issued
from backend.alerts import check_new_alerts
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="🧠 TerminusAI - Log Analyzer", layout="wide")
st.title("📊 TerminusAI — Log Analysis Dashboard")

# Refresh alerts
logs = get_all_logs()
alerts = check_new_alerts(logs)

st.sidebar.header("🔎 Log Summary")
st.sidebar.metric("Total Logs", len(logs))
st.sidebar.metric("Detected Alerts", len(alerts))

# Tabbed UI
tab1, tab2 = st.tabs(["📝 Raw Logs", "🚨 Alerts"])

# ──────── RAW LOGS TAB ──────── #
with tab1:
    st.subheader("📝 Parsed Logs")
    if not logs:
        st.info("No logs found yet.")
    else:
        for i, log in enumerate(reversed(logs[-100:])):
            st.code(f"{log['timestamp']} | {log['level']} | {log['message']}")

# ──────── ALERTS TAB ──────── #
with tab2:
    st.subheader("🚨 Alert Monitor")

    if not alerts:
        st.success("No critical alerts! 🎉")
    else:
        for i, alert in enumerate(reversed(alerts[-50:])):
            st.error(f"**[{alert['type']}]** — {alert['message']}")
            with st.expander("🔍 View Raw Log"):
                st.json(alert["raw"])

        if st.button("✅ Acknowledge All Alerts"):
            for i in range(len(alerts)):
                mark_alert_issued(i)
            st.success("All alerts acknowledged.")