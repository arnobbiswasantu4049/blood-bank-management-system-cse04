import streamlit as st
import pandas as pd
from db import run_query

STATUS_COLOR = {
    'Pending': '#fbbf24', 'Approved': '#22c55e',
    'Rejected': '#ef4444', 'Fulfilled': '#3b82f6'
}

def show():
    role = st.session_state.role
    uid  = st.session_state.user_id

    st.markdown('<div class="page-title">📋 <span>Blood Requests</span></div>', unsafe_allow_html=True)

    # ── New request (patient only) ──
    if role == "patient":
        patient = run_query("""
            SELECT p.id FROM patients p
            JOIN students s ON p.student_id = s.id
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))

        if patient:
            pid = patient[0]['id']
            st.markdown('<div class="section-header">🩸 Make a Blood Request</div>', unsafe_allow_html=True)
            with st.form("new_request"):
                c1, c2, c3 = st.columns(3)
                with c1:
                    bg = st.selectbox("Blood Group Needed", ["A+","A-","B+","B-","AB+","AB-","O+","O-"])
                with c2:
                    units = st.number_input("Units Needed", min_value=1, max_value=5, value=1)
                with c3:
                    req_date = st.date_input("Required By")
                submitted = st.form_submit_button("📩 Submit Request", type="primary", use_container_width=True)
                if submitted:
                    run_query(
                        "INSERT INTO blood_requests (patient_id, blood_group, units_needed, required_date) VALUES (%s,%s,%s,%s)",
                        (pid, bg, units, req_date), fetch=False
                    )
                    st.success("✅ Request submitted! Admin will review it.")
                    st.rerun()
        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── View requests ──
    if role == "admin":
        requests = run_query("""
            SELECT br.id, s.name, s.roll, br.blood_group,
                   br.units_needed, br.required_date,
                   br.status, p.hospital
            FROM blood_requests br
            JOIN patients p ON br.patient_id = p.id
            JOIN students s ON p.student_id = s.id
            ORDER BY br.request_date DESC
        """)
    else:
        requests = run_query("""
            SELECT br.id, s.name, s.roll, br.blood_group,
                   br.units_needed, br.required_date,
                   br.status, p.hospital
            FROM blood_requests br
            JOIN patients p ON br.patient_id = p.id
            JOIN students s ON p.student_id = s.id
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
            ORDER BY br.request_date DESC
        """, (uid,))

    # ── Stats ──
    if requests:
        all_status = [r['status'] for r in requests]
        c1, c2, c3, c4 = st.columns(4)
        for col, status, color in [
            (c1, 'Pending', '#fbbf24'),
            (c2, 'Approved', '#22c55e'),
            (c3, 'Rejected', '#ef4444'),
            (c4, 'Fulfilled', '#3b82f6'),
        ]:
            cnt = all_status.count(status)
            with col:
                st.markdown(f"""
                <div class="metric-card" style="border-color:{color}44;">
                    <div style="font-size:1.8rem;font-weight:700;color:{color};">{cnt}</div>
                    <div class="metric-label">{status}</div>
                </div>""", unsafe_allow_html=True)

        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Table + Admin approve/reject ──
    st.markdown('<div class="section-header">📋 All Requests</div>', unsafe_allow_html=True)

    status_filter = st.selectbox("Filter by Status", ["All", "Pending", "Approved", "Rejected", "Fulfilled"])

    if requests:
        filtered = [r for r in requests if status_filter == "All" or r['status'] == status_filter]
        if filtered:
            df = pd.DataFrame(filtered)
            df.columns = ['ID','Name','Roll','Blood Group','Units','Required Date','Status','Hospital']
            st.dataframe(df.drop(columns=['ID']), use_container_width=True, hide_index=True)

            # Admin: update status
            if role == "admin":
                st.markdown('<div class="section-header">⚙️ Update Request Status</div>', unsafe_allow_html=True)
                pending_ids = [r['id'] for r in filtered if r['status'] == 'Pending']
                if pending_ids:
                    with st.form("update_status"):
                        c1, c2 = st.columns(2)
                        with c1:
                            req_id = st.selectbox("Request ID", pending_ids)
                        with c2:
                            new_status = st.selectbox("New Status", ["Approved", "Rejected", "Fulfilled"])
                        submitted = st.form_submit_button("✅ Update", type="primary", use_container_width=True)
                        if submitted:
                            run_query(
                                "UPDATE blood_requests SET status=%s WHERE id=%s",
                                (new_status, req_id), fetch=False
                            )
                            if new_status in ('Approved', 'Fulfilled'):
                                req = run_query("SELECT blood_group, units_needed FROM blood_requests WHERE id=%s", (req_id,))
                                if req:
                                    run_query(
                                        "UPDATE blood_stock SET units_available = units_available - %s WHERE blood_group=%s",
                                        (req[0]['units_needed'], req[0]['blood_group']), fetch=False
                                    )
                            st.success(f"✅ Request #{req_id} updated to {new_status}!")
                            st.rerun()
                else:
                    st.info("No pending requests to update.")
        else:
            st.warning("No requests match the selected filter.")
    else:
        st.info("No blood requests found.")