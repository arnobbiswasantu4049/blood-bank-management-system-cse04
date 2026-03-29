import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from db import run_query

DARK_BG  = "rgba(0,0,0,0)"
GRID_CLR = "rgba(255,255,255,0.08)"
TEXT_CLR = "rgba(255,255,255,0.8)"
RED      = "#ef4444"

TABLE_STYLE = """
<style>
.custom-table {
    width: 100%;
    border-collapse: collapse;
    background: rgba(255,255,255,0.04);
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
}
.custom-table thead tr {
    background: rgba(255,255,255,0.07);
    border-bottom: 1px solid rgba(255,255,255,0.12);
}
.custom-table th {
    padding: 13px 16px;
    text-align: left;
    color: rgba(255,255,255,0.45);
    font-weight: 500;
    font-size: 0.82rem;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
.custom-table tbody tr {
    border-bottom: 1px solid rgba(255,255,255,0.05);
    transition: background 0.2s;
}
.custom-table tbody tr:hover {
    background: rgba(239,68,68,0.07);
}
.custom-table tbody tr:last-child {
    border-bottom: none;
}
.custom-table td {
    padding: 12px 16px;
    color: rgba(255,255,255,0.88);
    font-size: 0.9rem;
}
</style>
"""

def plot_cfg(fig):
    fig.update_layout(
        paper_bgcolor=DARK_BG,
        plot_bgcolor=DARK_BG,
        font=dict(color=TEXT_CLR, family="Poppins"),
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=TEXT_CLR)),
        xaxis=dict(gridcolor=GRID_CLR, color=TEXT_CLR),
        yaxis=dict(gridcolor=GRID_CLR, color=TEXT_CLR),
    )
    return fig


def show():
    st.markdown('<div class="page-title">🏠 <span>Dashboard</span></div>', unsafe_allow_html=True)

    # ── Metric cards ──
    total_students  = run_query("SELECT COUNT(*) AS c FROM students")[0]['c']
    total_donors    = run_query("SELECT COUNT(*) AS c FROM donors")[0]['c']
    total_patients  = run_query("SELECT COUNT(DISTINCT patient_id) AS c FROM blood_requests WHERE status='Pending'")[0]['c']
    pending_req     = run_query("SELECT COUNT(*) AS c FROM blood_requests WHERE status='Pending'")[0]['c']
    total_units     = run_query("SELECT SUM(units_available) AS c FROM blood_stock")[0]['c'] or 0
    total_donations = run_query("SELECT COUNT(*) AS c FROM donations")[0]['c']

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    cards = [
        (c1, "👥", total_students,  "Total Students"),
        (c2, "💉", total_donors,    "Donors"),
        (c3, "🏥", total_patients,  "Patients"),
        (c4, "📋", pending_req,     "Pending Requests"),
        (c5, "🩸", total_units,     "Blood Units"),
        (c6, "✅", total_donations, "Total Donations"),
    ]
    for col, icon, val, label in cards:
        with col:
            st.markdown(
                '<div class="metric-card">'
                '<div class="metric-icon">' + icon + '</div>'
                '<div class="metric-value">' + str(val) + '</div>'
                '<div class="metric-label">' + label + '</div>'
                '</div>',
                unsafe_allow_html=True
            )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Row 1: Blood group pie + Stock bar ──
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-header">🩸 Blood Group Distribution</div>', unsafe_allow_html=True)
        data = run_query("SELECT blood_group, COUNT(*) AS cnt FROM students GROUP BY blood_group ORDER BY cnt DESC")
        if data:
            df = pd.DataFrame(data)
            colors = ["#ef4444","#f97316","#eab308","#22c55e","#3b82f6","#8b5cf6","#ec4899","#14b8a6"]
            fig = go.Figure(go.Pie(
                labels=df['blood_group'],
                values=df['cnt'],
                hole=0.5,
                marker=dict(colors=colors, line=dict(color='rgba(0,0,0,0.3)', width=2)),
                textinfo='label+percent',
                texttemplate='%{label}<br>%{value} (%{percent})',
                insidetextorientation='radial',
                textfont=dict(color='#fff', size=13),
                pull=[0.05 if i == 0 else 0 for i in range(len(df))]
            ))
            fig.update_layout(
                paper_bgcolor=DARK_BG,
                plot_bgcolor=DARK_BG,
                font=dict(color=TEXT_CLR, family="Poppins"),
                margin=dict(l=10, r=10, t=30, b=10),
                legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=TEXT_CLR)),
                showlegend=True,
                annotations=[dict(
                    text="<b>" + str(sum(df['cnt'])) + "</b><br>Students",
                    x=0.5, y=0.5,
                    font=dict(size=15, color='#fff'),
                    showarrow=False
                )]
            )
            st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<div class="section-header">📦 Current Blood Stock</div>', unsafe_allow_html=True)
        stock = run_query("SELECT blood_group, units_available FROM blood_stock ORDER BY blood_group")
        if stock:
            df_s = pd.DataFrame(stock)
            colors_bar = [RED if u == 0 else "#22c55e" if u >= 3 else "#f97316"
                          for u in df_s['units_available']]
            fig2 = go.Figure(go.Bar(
                x=df_s['blood_group'],
                y=df_s['units_available'],
                marker=dict(color=colors_bar, line=dict(color='rgba(0,0,0,0.3)', width=1)),
                text=df_s['units_available'],
                textposition='outside',
                textfont=dict(color='#fff')
            ))
            plot_cfg(fig2)
            fig2.update_layout(showlegend=False)
            st.plotly_chart(fig2, use_container_width=True)

    # ── Row 2: Donation trend + Request status ──
    col3, col4 = st.columns(2)

    with col3:
        st.markdown('<div class="section-header">📈 Donation Trend</div>', unsafe_allow_html=True)
        trend = run_query("""
            SELECT MONTHNAME(donation_date) AS month,
                   MONTH(donation_date) AS mnum,
                   SUM(units) AS total
            FROM donations
            GROUP BY mnum, month
            ORDER BY mnum
        """)
        if trend:
            df_t = pd.DataFrame(trend)
            fig3 = go.Figure()
            fig3.add_trace(go.Scatter(
                x=df_t['month'], y=df_t['total'],
                mode='lines+markers',
                line=dict(color=RED, width=3),
                marker=dict(size=10, color=RED, line=dict(color='#fff', width=2)),
                fill='tozeroy',
                fillcolor='rgba(239,68,68,0.12)',
                name='Donations'
            ))
            plot_cfg(fig3)
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.info("No donation trend data yet.")

    with col4:
        st.markdown('<div class="section-header">📋 Request Status Overview</div>', unsafe_allow_html=True)
        req_status = run_query("SELECT status, COUNT(*) AS cnt FROM blood_requests GROUP BY status")
        if req_status:
            df_r = pd.DataFrame(req_status)
            status_colors = {
                'Pending': '#fbbf24', 'Approved': '#22c55e',
                'Rejected': '#ef4444', 'Fulfilled': '#3b82f6'
            }
            colors_r = [status_colors.get(s, '#888') for s in df_r['status']]
            fig4 = go.Figure(go.Bar(
                x=df_r['status'], y=df_r['cnt'],
                marker=dict(color=colors_r),
                text=df_r['cnt'],
                textposition='outside',
                textfont=dict(color='#fff')
            ))
            plot_cfg(fig4)
            fig4.update_layout(showlegend=False)
            st.plotly_chart(fig4, use_container_width=True)

    # ── Recent Blood Requests ──
    st.markdown('<div class="section-header">⚡ Recent Blood Requests</div>', unsafe_allow_html=True)

    recent = run_query("""
        SELECT s.name, s.roll, br.blood_group, br.units_needed,
               br.required_date, br.status
        FROM blood_requests br
        JOIN patients p ON br.patient_id = p.id
        JOIN students s ON p.student_id = s.id
        ORDER BY br.request_date DESC LIMIT 8
    """)

    if recent:
        status_colors = {
            'Pending':  '#fbbf24',
            'Approved': '#22c55e',
            'Rejected': '#ef4444',
            'Fulfilled':'#3b82f6'
        }

        rows_html = ""
        for r in recent:
            color = status_colors.get(r['status'], '#888')
            badge = (
                "<span style='background:" + color + ";color:#000;padding:3px 14px;"
                "border-radius:20px;font-size:0.78rem;font-weight:700;"
                "display:inline-block;'>" + r['status'] + "</span>"
            )
            rows_html += (
                "<tr>"
                "<td>" + str(r['name']) + "</td>"
                "<td style='color:rgba(255,255,255,0.55);'>" + str(r['roll']) + "</td>"
                "<td><b style='color:#ef4444;'>" + str(r['blood_group']) + "</b></td>"
                "<td style='text-align:center;'>" + str(r['units_needed']) + "</td>"
                "<td style='color:rgba(255,255,255,0.65);'>" + str(r['required_date']) + "</td>"
                "<td>" + badge + "</td>"
                "</tr>"
            )

        table_html = (
            TABLE_STYLE +
            "<table class='custom-table'>"
            "<thead><tr>"
            "<th>Name</th><th>Roll</th><th>Blood Group</th>"
            "<th style='text-align:center;'>Units</th>"
            "<th>Required Date</th><th>Status</th>"
            "</tr></thead>"
            "<tbody>" + rows_html + "</tbody>"
            "</table>"
        )

        st.markdown(table_html, unsafe_allow_html=True)
    else:
        st.info("No requests yet.")