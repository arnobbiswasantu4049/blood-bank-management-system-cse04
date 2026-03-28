import streamlit as st
import pandas as pd
from db import run_query

def show():
    st.markdown('<div class="page-title">⚙️ <span>Manage Donations</span></div>', unsafe_allow_html=True)

    donations = run_query("""
        SELECT s.name, s.roll, dn.blood_group, dn.units,
               dn.donation_date, dn.notes
        FROM donations dn
        JOIN donors d ON dn.donor_id = d.id
        JOIN students s ON d.student_id = s.id
        ORDER BY dn.donation_date DESC
    """)

    if donations:
        df = pd.DataFrame(donations)
        df.columns = ['Name','Roll','Blood Group','Units','Date','Notes']
        st.markdown(f'<div class="section-header">Total Records: {len(df)}</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True, height=500)
    else:
        st.info("No donation records found.")