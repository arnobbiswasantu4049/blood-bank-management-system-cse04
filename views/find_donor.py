import streamlit as st
import pandas as pd
from db import run_query

def show():
    st.markdown('<div class="page-title">🔍 <span>Find Donor</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">Search by Blood Group</div>', unsafe_allow_html=True)
    bg = st.selectbox("Select Blood Group", ["A+","A-","B+","B-","AB+","AB-","O+","O-"])

    if st.button("🔍 Search", type="primary"):
        donors = run_query("""
            SELECT s.name, s.roll, s.phone, s.address,
                   d.last_donation_date, d.total_donations
            FROM donors d
            JOIN students s ON d.student_id = s.id
            WHERE s.blood_group = %s AND d.is_eligible = TRUE
            ORDER BY d.total_donations DESC
        """, (bg,))

        stock = run_query("SELECT units_available FROM blood_stock WHERE blood_group = %s", (bg,))
        units = stock[0]['units_available'] if stock else 0

        col1, col2 = st.columns(2)
        with col1:
            color = "#ef4444" if units == 0 else "#22c55e"
            st.markdown(f"""
            <div class="metric-card" style="border-color:{color}55;">
                <div style="font-size:2rem;font-weight:800;color:{color};">{bg}</div>
                <div style="font-size:1.6rem;font-weight:700;color:#fff;">{units} units</div>
                <div class="metric-label">In Stock</div>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-value">{len(donors) if donors else 0}</div>
                <div class="metric-label">Eligible Donors Found</div>
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

        if donors:
            df = pd.DataFrame(donors)
            df.columns = ['Name','Roll','Phone','Address','Last Donation','Total Donations']
            st.markdown(f'<div class="section-header">Available {bg} Donors</div>', unsafe_allow_html=True)
            st.dataframe(df, use_container_width=True, hide_index=True)
        else:
            st.warning(f"No eligible donors found for {bg}. Please contact the admin.")