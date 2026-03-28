import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from db import run_query

RED = "#ef4444"

def show():
    st.markdown('<div class="page-title">🩸 <span>Blood Stock</span></div>', unsafe_allow_html=True)

    stock = run_query("SELECT blood_group, units_available, last_updated FROM blood_stock ORDER BY blood_group")

    # ── Stock cards ──
    cols = st.columns(4)
    for i, row in enumerate(stock):
        bg    = row['blood_group']
        units = row['units_available']
        color = "#ef4444" if units == 0 else "#f97316" if units <= 2 else "#22c55e"
        status = "❌ Empty" if units == 0 else "⚠️ Low" if units <= 2 else "✅ Available"
        with cols[i % 4]:
            st.markdown(f"""
            <div class="metric-card" style="border-color:{color}33;">
                <div style="font-size:2.5rem; font-weight:800; color:{color};">{bg}</div>
                <div style="font-size:1.8rem; font-weight:700; color:#fff;">{units} units</div>
                <div style="font-size:0.82rem; color:rgba(255,255,255,0.5); margin-top:4px;">{status}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Gauge chart for each blood group ──
    st.markdown('<div class="section-header">📊 Stock Level Gauge</div>', unsafe_allow_html=True)

    df = pd.DataFrame(stock)
    max_units = max(df['units_available'].max(), 5)

    fig = go.Figure()
    colors = ["#ef4444","#f97316","#eab308","#22c55e","#3b82f6","#8b5cf6","#ec4899","#14b8a6"]

    for i, row in enumerate(stock):
        fig.add_trace(go.Bar(
            name=row['blood_group'],
            x=[row['blood_group']],
            y=[row['units_available']],
            marker_color=colors[i],
            text=[f"{row['units_available']} units"],
            textposition='outside',
            textfont=dict(color='#fff', size=13),
        ))

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="rgba(255,255,255,0.8)", family="Poppins"),
        showlegend=False,
        margin=dict(l=10, r=10, t=30, b=10),
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)", color="rgba(255,255,255,0.8)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)", color="rgba(255,255,255,0.8)"),
        bargap=0.3,
        height=380,
    )
    st.plotly_chart(fig, use_container_width=True)

    # ── Summary ──
    st.markdown('<div class="section-header">📋 Summary Table</div>', unsafe_allow_html=True)
    df['Status'] = df['units_available'].apply(
        lambda x: "Empty" if x == 0 else "Low" if x <= 2 else "Good"
    )
    df.columns = ['Blood Group', 'Units Available', 'Last Updated', 'Status']
    st.dataframe(df[['Blood Group', 'Units Available', 'Status']], use_container_width=True, hide_index=True)