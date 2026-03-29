import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from db import run_query
from views.table_helper import render_table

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
            st.markdown(
                "<div class='metric-card' style='border-color:" + color + "33;'>"
                "<div style='font-size:2.5rem;font-weight:800;color:" + color + ";'>" + bg + "</div>"
                "<div style='font-size:1.8rem;font-weight:700;color:#fff;'>" + str(units) + " units</div>"
                "<div style='font-size:0.82rem;color:rgba(255,255,255,0.5);margin-top:4px;'>" + status + "</div>"
                "</div>",
                unsafe_allow_html=True
            )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Bar chart ──
    st.markdown('<div class="section-header">📊 Stock Level Chart</div>', unsafe_allow_html=True)
    df = pd.DataFrame(stock)
    colors = [RED if u == 0 else "#f97316" if u <= 2 else "#22c55e" for u in df['units_available']]

    fig = go.Figure(go.Bar(
        x=df['blood_group'],
        y=df['units_available'],
        marker=dict(color=colors, line=dict(color='rgba(0,0,0,0.3)', width=1)),
        text=df['units_available'],
        textposition='outside',
        textfont=dict(color='#fff', size=13),
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="rgba(255,255,255,0.8)", family="Poppins"),
        showlegend=False,
        margin=dict(l=10, r=10, t=20, b=10),
        xaxis=dict(gridcolor="rgba(255,255,255,0.08)", color="rgba(255,255,255,0.8)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.08)", color="rgba(255,255,255,0.8)"),
        bargap=0.3,
        height=360,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Summary table (custom HTML) ──
    st.markdown('<div class="section-header">📋 Summary Table</div>', unsafe_allow_html=True)

    rows = []
    for row in stock:
        units = row['units_available']
        if units == 0:
            status_cell = "<span style='color:#ef4444;font-weight:700;'>❌ Empty</span>"
        elif units <= 2:
            status_cell = "<span style='color:#f97316;font-weight:700;'>⚠️ Low</span>"
        else:
            status_cell = "<span style='color:#22c55e;font-weight:700;'>✅ Good</span>"

        bg_cell = "<b style='color:#ef4444;font-size:1.1rem;'>" + str(row['blood_group']) + "</b>"
        units_cell = "<b style='color:#fff;'>" + str(units) + " units</b>"
        updated = str(row['last_updated'])[:16] if row['last_updated'] else 'N/A'

        rows.append([bg_cell, units_cell, status_cell, updated])

    table_html = render_table(
        ["Blood Group", "Units Available", "Status", "Last Updated"],
        rows
    )
    st.markdown(table_html, unsafe_allow_html=True)