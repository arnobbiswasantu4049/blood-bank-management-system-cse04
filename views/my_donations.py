import streamlit as st
import pandas as pd
from db import run_query

def show():
    uid = st.session_state.user_id
    st.markdown('<div class="page-title">💉 <span>My Donations</span></div>', unsafe_allow_html=True)

    donations = run_query("""
        SELECT dn.blood_group, dn.units, dn.donation_date, dn.notes
        FROM donations dn
        JOIN donors d ON dn.donor_id = d.id
        JOIN students s ON d.student_id = s.id
        JOIN users u ON s.user_id = u.id
        WHERE u.id = %s
        ORDER BY dn.donation_date DESC
    """, (uid,))

    total_donations = len(donations)
    total_units = sum(d['units'] for d in donations) if donations else 0

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-icon">💉</div><div class="metric-value">{total_donations}</div><div class="metric-label">Times Donated</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-icon">🩸</div><div class="metric-value">{total_units}</div><div class="metric-label">Total Units Given</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    if donations:
        df = pd.DataFrame(donations)
        df.columns = ['Blood Group','Units','Date','Notes']
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("You haven't donated yet. 💙 Consider donating to help your classmates!")