import streamlit as st
import pandas as pd
from agent import run_agent

import os

if not os.path.exists("cloud_data.csv"):
    import generate_data

st.set_page_config(page_title="AI FinOps Agent", layout="wide")

st.title("🤖 AI Platform Cost Optimization Agent")

# -------- RUN AGENT SAFELY -------- #
try:
    data = run_agent()

    # -------- KPIs -------- #
    total_cost = data["cost_usd"].sum()
    total_savings = data["potential_savings"].sum()
    idle_vms = data["idle_vm"].sum()
    wasted_storage = data["wasted_storage"].sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Cost", f"${total_cost:,.2f}")
    col2.metric("💸 Potential Savings", f"${total_savings:,.2f}")
    col3.metric("🖥️ Idle VMs", int(idle_vms))
    col4.metric("📦 Wasted Storage", f"{wasted_storage:,.0f} GB")

    # -------- DATA WASTE INSIGHT -------- #

    total_unnecessary = data["unnecessary_data"].sum()
    total_data = data["data_processed_gb"].sum()

    reduction_percent = (total_unnecessary / total_data) * 100

    st.error(f"""
    🚨 **Data Waste Detected**

    Out of {total_data:,.0f} GB processed,
    **{total_unnecessary:,.0f} GB is unnecessary**

    👉 Potential reduction: {reduction_percent:.1f}%
    """)

    # -------- DATA OPTIMIZATION INSIGHT -------- #
    st.subheader("📊 Data Optimization Opportunity")

    total_data = data["data_processed_gb"].sum()
    optimized_data = total_data * 0.6

    st.success(f"Reduce data from {total_data:.0f} GB → {optimized_data:.0f} GB")

    # -------- CHARTS -------- #
    st.subheader("📈 Resource Distribution")
    st.bar_chart(data["resource_type"].value_counts())

    st.subheader("💰 Cost by Resource Type")
    st.bar_chart(data.groupby("resource_type")["cost_usd"].sum())

    # -------- KEY ISSUES -------- #
    st.subheader("🚨 Key Issues Detected")

    st.write("Idle VMs:", int(data["idle_vm"].sum()))
    st.write("High Wasted Storage:", int((data["wasted_storage"] > 300).sum()))
    st.write("Inefficient Pipelines:", int(data["low_data_usage"].sum()))
    st.write("Downtime Issues:", int(data["high_downtime"].sum()))

    # -------- FILTER -------- #
    st.subheader("🔍 Filter Data")

    resource_filter = st.selectbox(
        "Select Resource Type",
        ["All"] + list(data["resource_type"].unique())
    )

    if resource_filter != "All":
        data = data[data["resource_type"] == resource_filter]

    # -------- RECOMMENDATIONS TABLE -------- #
    st.subheader("🚀 Optimization Recommendations")

    st.dataframe(data[[
        "resource_type",
        "cost_usd",
        "cpu_usage",
        "storage_gb",
        "recommendation",
        "potential_savings"
    ]])

    # -------- AI INSIGHTS -------- #
    st.subheader("🧠 AI Insights")

    for i in range(min(5, len(data))):
        st.info(data.iloc[i]["insight"])

    # -------- BUSINESS SUMMARY -------- #
    st.subheader("📊 Business Summary")

    st.write(f"""
    ✅ Total Potential Savings: **${total_savings:,.2f}**

    Key optimization areas:
    - Idle infrastructure
    - Over-provisioned storage
    - Excess data ingestion
    - Pipeline inefficiencies

    🎯 This AI agent helps reduce cloud/platform costs while improving efficiency.
    """)

# -------- ERROR HANDLING -------- #
except Exception as e:
    st.error(f"🚨 Error in app: {e}")
    st.stop()
