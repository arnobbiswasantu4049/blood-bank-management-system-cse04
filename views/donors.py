import streamlit as st
import pandas as pd
from db import run_query

def show():
    st.markdown('<div class="page-title">💉 <span>Donors</span></div>', unsafe_allow_html=True)

    donors = run_query("""
        SELECT s.name, s.roll, s.blood_group, s.phone,
               d.total_donations, d.last_donation_date,
               CASE WHEN d.is_eligible THEN 'Eligible' ELSE 'Not Eligible' END AS status
        FROM donors d
        JOIN students s ON d.student_id = s.id
        ORDER BY d.total_donations DESC
    """)

    # ── Stats ──
    total   = len(donors)
    eligible = sum(1 for d in donors if d['status'] == 'Eligible')
    donated  = sum(1 for d in donors if d['total_donations'] > 0)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-icon">💉</div><div class="metric-value">{total}</div><div class="metric-label">Total Donors</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-icon">✅</div><div class="metric-value">{eligible}</div><div class="metric-label">Eligible Now</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><div class="metric-icon">🩸</div><div class="metric-value">{donated}</div><div class="metric-label">Have Donated</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Filter ──
    bg_filter = st.selectbox("Filter by Blood Group", ["All","A+","A-","B+","B-","AB+","AB-","O+","O-"])

    if donors:
        df = pd.DataFrame(donors)
        df.columns = ['Name','Roll','Blood Group','Phone','Total Donations','Last Donation','Status']
        if bg_filter != "All":
            df = df[df['Blood Group'] == bg_filter]
        st.markdown(f'<div class="section-header">Showing {len(df)} donors</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True, height=460)

    # ── Add new donation ──
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">➕ Record New Donation</div>', unsafe_allow_html=True)

    all_donors = run_query("""
        SELECT d.id, s.name, s.roll, s.blood_group
        FROM donors d JOIN students s ON d.student_id = s.id
        WHERE d.is_eligible = TRUE
    """)

    if all_donors:
        donor_options = {f"{d['name']} ({d['roll']}) — {d['blood_group']}": d['id'] for d in all_donors}
        with st.form("add_donation"):
            col1, col2, col3 = st.columns(3)
            with col1:
                selected = st.selectbox("Select Donor", list(donor_options.keys()))
            with col2:
                units = st.number_input("Units", min_value=1, max_value=2, value=1)
            with col3:
                date = st.date_input("Donation Date")
            notes = st.text_input("Notes (optional)")
            submitted = st.form_submit_button("💾 Save Donation", type="primary", use_container_width=True)

            if submitted:
                donor_id = donor_options[selected]
                bg_query = run_query("""
                    SELECT s.blood_group FROM donors d JOIN students s ON d.student_id=s.id WHERE d.id=%s
                """, (donor_id,))
                bg = bg_query[0]['blood_group']

                run_query(
                    "INSERT INTO donations (donor_id, blood_group, units, donation_date, notes) VALUES (%s,%s,%s,%s,%s)",
                    (donor_id, bg, units, date, notes), fetch=False
                )
                run_query(
                    "UPDATE blood_stock SET units_available = units_available + %s WHERE blood_group = %s",
                    (units, bg), fetch=False
                )
                run_query(
                    "UPDATE donors SET total_donations = total_donations + %s, last_donation_date = %s WHERE id = %s",
                    (1, date, donor_id), fetch=False
                )
                run_query(
                    "INSERT INTO transactions (donation_id, blood_group, units, transaction_type) VALUES ((SELECT MAX(id) FROM donations), %s, %s, 'IN')",
                    (bg, units), fetch=False
                )
                st.success(f"✅ Donation recorded! Blood stock updated for {bg}.")
                st.rerun()