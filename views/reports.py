import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from db import run_query

DARK_BG  = "rgba(0,0,0,0)"
GRID_CLR = "rgba(255,255,255,0.08)"
TEXT_CLR = "rgba(255,255,255,0.8)"

def cfg(fig):
    fig.update_layout(
        paper_bgcolor=DARK_BG, plot_bgcolor=DARK_BG,
        font=dict(color=TEXT_CLR, family="Poppins"),
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
        xaxis=dict(gridcolor=GRID_CLR, color=TEXT_CLR),
        yaxis=dict(gridcolor=GRID_CLR, color=TEXT_CLR),
    )
    return fig

def show():
    st.markdown('<div class="page-title">📊 <span>Reports & Charts</span></div>', unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["🩸 Blood Distribution", "💉 Donation Stats", "📋 Request Analysis", "👥 Student Stats"])

    # ── Tab 1: Blood Distribution ──
    with tab1:
        col1, col2 = st.columns(2)

        with col1:
            st.markdown('<div class="section-header">Blood Group — Donut Chart</div>', unsafe_allow_html=True)
            data = run_query("SELECT blood_group, COUNT(*) AS cnt FROM students GROUP BY blood_group ORDER BY cnt DESC")
            df = pd.DataFrame(data)
            colors = ["#ef4444","#f97316","#eab308","#22c55e","#3b82f6","#8b5cf6","#ec4899","#14b8a6"]
            fig = go.Figure(go.Pie(
                labels=df['blood_group'], values=df['cnt'],
                hole=0.55,
                marker=dict(colors=colors, line=dict(color='rgba(0,0,0,0.4)', width=2)),
                textinfo='label+value',
                textfont=dict(color='#fff', size=13),
            ))
            fig.update_layout(
                paper_bgcolor=DARK_BG,
                font=dict(color=TEXT_CLR, family="Poppins"),
                margin=dict(l=10,r=10,t=30,b=10),
                legend=dict(bgcolor="rgba(0,0,0,0)"),
                annotations=[dict(text="<b>Students</b>", x=0.5, y=0.5,
                                  font=dict(size=14,color='#fff'), showarrow=False)]
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown('<div class="section-header">Blood Stock — Radial</div>', unsafe_allow_html=True)
            stock = run_query("SELECT blood_group, units_available FROM blood_stock")
            df_s = pd.DataFrame(stock)
            colors_s = ["#ef4444" if u==0 else "#f97316" if u<=2 else "#22c55e"
                        for u in df_s['units_available']]
            fig2 = go.Figure(go.Barpolar(
                r=df_s['units_available'],
                theta=df_s['blood_group'],
                marker=dict(color=colors_s, line=dict(color='rgba(0,0,0,0.3)', width=1)),
                opacity=0.85,
            ))
            fig2.update_layout(
                paper_bgcolor=DARK_BG,
                polar=dict(
                    bgcolor="rgba(0,0,0,0)",
                    radialaxis=dict(visible=True, color=TEXT_CLR, gridcolor=GRID_CLR),
                    angularaxis=dict(color=TEXT_CLR, gridcolor=GRID_CLR),
                ),
                font=dict(color=TEXT_CLR, family="Poppins"),
                margin=dict(l=20,r=20,t=30,b=20),
                showlegend=False,
            )
            st.plotly_chart(fig2, use_container_width=True)

    # ── Tab 2: Donation Stats ──
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="section-header">Monthly Donation Trend</div>', unsafe_allow_html=True)
            trend = run_query("""
                SELECT MONTHNAME(donation_date) AS month,
                       MONTH(donation_date) AS mnum,
                       SUM(units) AS total
                FROM donations
                GROUP BY mnum, month ORDER BY mnum
            """)
            if trend:
                df_t = pd.DataFrame(trend)
                fig3 = go.Figure()
                fig3.add_trace(go.Scatter(
                    x=df_t['month'], y=df_t['total'],
                    mode='lines+markers+text',
                    text=df_t['total'], textposition='top center',
                    textfont=dict(color='#fff'),
                    line=dict(color='#ef4444', width=3),
                    marker=dict(size=12, color='#ef4444', line=dict(color='#fff', width=2)),
                    fill='tozeroy', fillcolor='rgba(239,68,68,0.1)',
                ))
                st.plotly_chart(cfg(fig3), use_container_width=True)

        with col2:
            st.markdown('<div class="section-header">Donations by Blood Group</div>', unsafe_allow_html=True)
            bg_don = run_query("""
                SELECT blood_group, SUM(units) AS total_units, COUNT(*) AS times
                FROM donations GROUP BY blood_group
            """)
            if bg_don:
                df_bd = pd.DataFrame(bg_don)
                fig4 = go.Figure(go.Bar(
                    x=df_bd['blood_group'], y=df_bd['total_units'],
                    marker=dict(
                        color=df_bd['total_units'],
                        colorscale=[[0,'#3b82f6'],[0.5,'#ef4444'],[1,'#fbbf24']],
                        showscale=True
                    ),
                    text=df_bd['total_units'], textposition='outside',
                    textfont=dict(color='#fff'),
                ))
                st.plotly_chart(cfg(fig4), use_container_width=True)

        # Top donors table
        st.markdown('<div class="section-header">🏆 Top Donors</div>', unsafe_allow_html=True)
        top_donors = run_query("""
            SELECT s.name, s.roll, s.blood_group,
                   d.total_donations, d.last_donation_date
            FROM donors d JOIN students s ON d.student_id = s.id
            WHERE d.total_donations > 0
            ORDER BY d.total_donations DESC LIMIT 10
        """)
        if top_donors:
            from views.table_helper import render_table
            bg_colors = {
                'A+': '#ef4444', 'A-': '#f97316', 'B+': '#3b82f6', 'B-': '#8b5cf6',
                'AB+': '#22c55e', 'AB-': '#14b8a6', 'O+': '#eab308', 'O-': '#ec4899'
            }
            rows = []
            for d in top_donors:
                bg = str(d['blood_group'])
                color = bg_colors.get(bg, '#ef4444')
                rows.append([
                    str(d['name']),
                    "<span style=\"color:rgba(255,255,255,0.55);\">" + str(d['roll']) + "</span>",
                    "<b style=\"color:" + color + ";\">" + bg + "</b>",
                    "<b style=\"color:#22c55e;\">" + str(d['total_donations']) + "x</b>",
                    str(d['last_donation_date'] or 'N/A'),
                ])
            st.markdown(render_table(
                ["Name", "Roll", "Blood Group", "Total Donations", "Last Donation"],
                rows
            ), unsafe_allow_html=True)

    # ── Tab 3: Request Analysis ──
    with tab3:
        req_stat = run_query("SELECT status, COUNT(*) AS cnt FROM blood_requests GROUP BY status")
        req_bg   = run_query("SELECT blood_group, COUNT(*) AS cnt FROM blood_requests GROUP BY blood_group ORDER BY cnt DESC")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="section-header">Request Status — Pie</div>', unsafe_allow_html=True)
            if req_stat:
                df_rs = pd.DataFrame(req_stat)
                status_colors = {'Pending':'#fbbf24','Approved':'#22c55e','Rejected':'#ef4444','Fulfilled':'#3b82f6'}
                colors_r = [status_colors.get(s,'#888') for s in df_rs['status']]
                fig5 = go.Figure(go.Pie(
                    labels=df_rs['status'], values=df_rs['cnt'],
                    marker=dict(colors=colors_r, line=dict(color='rgba(0,0,0,0.3)',width=2)),
                    textinfo='label+percent+value',
                    textfont=dict(color='#fff'),
                ))
                fig5.update_layout(
                    paper_bgcolor=DARK_BG,
                    font=dict(color=TEXT_CLR, family="Poppins"),
                    margin=dict(l=10,r=10,t=30,b=10),
                    legend=dict(bgcolor="rgba(0,0,0,0)"),
                )
                st.plotly_chart(fig5, use_container_width=True)

        with col2:
            st.markdown('<div class="section-header">Most Requested Blood Groups</div>', unsafe_allow_html=True)
            if req_bg:
                df_rb = pd.DataFrame(req_bg)
                fig6 = go.Figure(go.Bar(
                    x=df_rb['cnt'], y=df_rb['blood_group'],
                    orientation='h',
                    marker=dict(color='#ef4444', opacity=0.85),
                    text=df_rb['cnt'], textposition='outside',
                    textfont=dict(color='#fff'),
                ))
                cfg(fig6)
                fig6.update_layout(yaxis=dict(color=TEXT_CLR, gridcolor=GRID_CLR, autorange='reversed'))
                st.plotly_chart(fig6, use_container_width=True)

    # ── Tab 4: Student Stats ──
    with tab4:
        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="section-header">Gender Distribution</div>', unsafe_allow_html=True)
            gender = run_query("SELECT gender, COUNT(*) AS cnt FROM students GROUP BY gender")
            df_g = pd.DataFrame(gender)
            fig7 = go.Figure(go.Pie(
                labels=df_g['gender'], values=df_g['cnt'],
                marker=dict(colors=['#3b82f6','#ec4899'],
                            line=dict(color='rgba(0,0,0,0.3)',width=2)),
                textinfo='label+percent+value',
                textfont=dict(color='#fff'),
                hole=0.4,
            ))
            fig7.update_layout(
                paper_bgcolor=DARK_BG,
                font=dict(color=TEXT_CLR, family="Poppins"),
                margin=dict(l=10,r=10,t=30,b=10),
                legend=dict(bgcolor="rgba(0,0,0,0)"),
            )
            st.plotly_chart(fig7, use_container_width=True)

        with col2:
            st.markdown('<div class="section-header">Students by Area</div>', unsafe_allow_html=True)
            area = run_query("""
                SELECT SUBSTRING_INDEX(address, ',', -1) AS area,
                       COUNT(*) AS cnt
                FROM students
                GROUP BY area ORDER BY cnt DESC LIMIT 8
            """)
            if area:
                df_a = pd.DataFrame(area)
                fig8 = go.Figure(go.Bar(
                    x=df_a['area'].str.strip(),
                    y=df_a['cnt'],
                    marker=dict(
                        color=df_a['cnt'],
                        colorscale=[[0,'#8b5cf6'],[1,'#ef4444']]
                    ),
                    text=df_a['cnt'], textposition='outside',
                    textfont=dict(color='#fff'),
                ))
                cfg(fig8)
                st.plotly_chart(fig8, use_container_width=True)