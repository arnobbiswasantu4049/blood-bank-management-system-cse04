import streamlit as st
import pandas as pd
from db import run_query

def show():
    st.markdown('<div class="page-title">🏥 <span>Patients</span></div>', unsafe_allow_html=True)

    patients = run_query("""
        SELECT s.name, s.roll, s.blood_group, s.phone,
               p.hospital, p.reason
        FROM patients p
        JOIN students s ON p.student_id = s.id
        ORDER BY s.name
    """)

    total = len(patients)
    st.markdown(f'<div class="metric-card" style="max-width:200px;"><div class="metric-value">{total}</div><div class="metric-label">Total Patients</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    if patients:
        df = pd.DataFrame(patients)
        df.columns = ['Name','Roll','Blood Group','Phone','Hospital','Reason']
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No patients found.")