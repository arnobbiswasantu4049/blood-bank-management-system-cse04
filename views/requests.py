import streamlit as st
from db import run_query

TABLE_STYLE = """
<style>
.req-table {
    width: 100%;
    border-collapse: collapse;
    background: rgba(255,255,255,0.04);
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,0.08);
}
.req-table thead tr {
    background: rgba(255,255,255,0.07);
    border-bottom: 1px solid rgba(255,255,255,0.12);
}
.req-table th {
    padding: 13px 16px;
    text-align: left;
    color: rgba(255,255,255,0.45);
    font-weight: 500;
    font-size: 0.82rem;
    text-transform: uppercase;
}
.req-table tbody tr {
    border-bottom: 1px solid rgba(255,255,255,0.05);
    transition: background 0.2s;
}
.req-table tbody tr:hover { background: rgba(239,68,68,0.07); }
.req-table tbody tr:last-child { border-bottom: none; }
.req-table td {
    padding: 12px 16px;
    color: rgba(255,255,255,0.88);
    font-size: 0.9rem;
}
</style>
"""

STATUS_COLORS = {
    'Pending':  '#fbbf24',
    'Approved': '#22c55e',
    'Rejected': '#ef4444',
    'Fulfilled':'#3b82f6'
}

def badge(status):
    color = STATUS_COLORS.get(status, '#888')
    return (
        "<span style=\"background:" + color + ";color:#000;padding:3px 14px;"
        "border-radius:20px;font-size:0.78rem;font-weight:700;"
        "display:inline-block;\">" + status + "</span>"
    )


def notify_all_students(from_uid, request_id, blood_group, patient_name):
    all_users = run_query("""
        SELECT u.id AS user_id, s.blood_group
        FROM users u
        JOIN students s ON s.user_id = u.id
        WHERE u.id != %s AND u.role != 'admin'
    """, (from_uid,))

    for user in all_users:
        if user['blood_group'] == blood_group:
            msg = (patient_name + " urgently needs " + blood_group +
                   " blood! Your blood group matches. Please consider donating!")
        else:
            msg = (patient_name + " urgently needs " + blood_group +
                   " blood. Please spread the word if you know someone who can help!")
        run_query(
            "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
            (from_uid, user['user_id'], request_id, msg), fetch=False
        )


def notify_patient_status(admin_uid, request_id, status):
    patient_user = run_query("""
        SELECT u.id FROM users u
        JOIN students s ON s.user_id = u.id
        JOIN patients p ON p.student_id = s.id
        JOIN blood_requests br ON br.patient_id = p.id
        WHERE br.id = %s
    """, (request_id,))

    if patient_user:
        if status == "Approved":
            msg = "Good news! Your blood request has been APPROVED by admin."
        elif status == "Rejected":
            msg = "Sorry, your blood request has been REJECTED by admin."
        else:
            msg = "Your blood request has been marked as FULFILLED. Thank you!"
        run_query(
            "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
            (admin_uid, patient_user[0]['id'], request_id, msg), fetch=False
        )


def show():
    role = st.session_state.role
    uid  = st.session_state.user_id

    st.markdown('<div class="page-title">📋 <span>Blood Requests</span></div>', unsafe_allow_html=True)

    # ── New request form (everyone except admin) ──
    if role != "admin":
        patient = run_query("""
            SELECT p.id FROM patients p
            JOIN students s ON p.student_id = s.id
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))

        patient_name_q = run_query("""
            SELECT s.name FROM students s
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))
        patient_name = patient_name_q[0]['name'] if patient_name_q else "A student"

        if patient:
            pid = patient[0]['id']
            st.markdown('<div class="section-header">🩸 New Blood Request</div>', unsafe_allow_html=True)
            with st.form("new_request"):
                c1, c2, c3 = st.columns(3)
                with c1:
                    bg = st.selectbox("Blood Group", ["A+","A-","B+","B-","AB+","AB-","O+","O-"])
                with c2:
                    units = st.number_input("Units Needed", min_value=1, max_value=5, value=1)
                with c3:
                    req_date = st.date_input("Required By")
                submitted = st.form_submit_button("📩 Submit Request", type="primary", use_container_width=True)

                if submitted:
                    new_req_id = run_query(
                        "INSERT INTO blood_requests (patient_id, blood_group, units_needed, required_date) VALUES (%s,%s,%s,%s)",
                        (pid, bg, units, req_date), fetch=False
                    )
                    notify_all_students(uid, new_req_id, bg, patient_name)
                    admin = run_query("SELECT id FROM users WHERE role='admin' LIMIT 1")
                    if admin:
                        msg_admin = patient_name + " requested " + bg + " blood (" + str(units) + " unit). Please review."
                        run_query(
                            "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
                            (uid, admin[0]['id'], new_req_id, msg_admin), fetch=False
                        )
                    st.success("Request submitted! All " + bg + " donors have been notified.")
                    st.rerun()

        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Load requests ──
    if role == "admin":
        requests = run_query("""
            SELECT br.id, s.name, s.roll, br.blood_group,
                   br.units_needed, br.required_date, br.status, p.hospital
            FROM blood_requests br
            JOIN patients p ON br.patient_id = p.id
            JOIN students s ON p.student_id = s.id
            ORDER BY
                CASE br.status WHEN 'Pending' THEN 1 WHEN 'Approved' THEN 2
                               WHEN 'Fulfilled' THEN 3 ELSE 4 END,
                br.request_date DESC
        """)
    else:
        requests = run_query("""
            SELECT br.id, s.name, s.roll, br.blood_group,
                   br.units_needed, br.required_date, br.status, p.hospital
            FROM blood_requests br
            JOIN patients p ON br.patient_id = p.id
            JOIN students s ON p.student_id = s.id
            WHERE br.status IN ('Pending', 'Approved', 'Fulfilled', 'Rejected')
            ORDER BY br.request_date DESC
        """)

    if not requests:
        requests = []

    # ── Status summary cards ──
    if requests:
        all_status = [r['status'] for r in requests]
        c1, c2, c3, c4 = st.columns(4)
        for col, status, color in [
            (c1, 'Pending',   '#fbbf24'),
            (c2, 'Approved',  '#22c55e'),
            (c3, 'Rejected',  '#ef4444'),
            (c4, 'Fulfilled', '#3b82f6'),
        ]:
            cnt = all_status.count(status)
            with col:
                st.markdown(
                    "<div class=\"metric-card\" style=\"border-color:" + color + "44;\">"
                    "<div style=\"font-size:1.8rem;font-weight:700;color:" + color + ";\">" + str(cnt) + "</div>"
                    "<div class=\"metric-label\">" + status + "</div>"
                    "</div>",
                    unsafe_allow_html=True
                )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Admin: Approve/Reject panel ──
    if role == "admin":
        pending = [r for r in requests if r['status'] == 'Pending']
        if pending:
            st.markdown('<div class="section-header">Pending Requests — Action Required</div>', unsafe_allow_html=True)
            for r in pending:
                st.markdown(
                    "<div style=\"background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);"
                    "border-radius:12px;padding:1rem 1.2rem;margin-bottom:0.8rem;\">"
                    "<div style=\"display:flex;justify-content:space-between;align-items:center;\">"
                    "<div>"
                    "<span style=\"color:#fff;font-weight:600;font-size:1rem;\">" + str(r['name']) + "</span>"
                    "<span style=\"color:rgba(255,255,255,0.45);font-size:0.85rem;margin-left:10px;\">" + str(r['roll']) + "</span>"
                    "</div>"
                    "<span style=\"color:#ef4444;font-size:1.3rem;font-weight:800;\">" + str(r['blood_group']) + "</span>"
                    "</div>"
                    "<div style=\"color:rgba(255,255,255,0.55);font-size:0.85rem;margin-top:4px;\">"
                    "Units: <b style=\"color:#fff;\">" + str(r['units_needed']) + "</b> &nbsp;|&nbsp; "
                    "Required: <b style=\"color:#fff;\">" + str(r['required_date']) + "</b> &nbsp;|&nbsp; "
                    "Hospital: <b style=\"color:#fff;\">" + str(r['hospital'] or 'N/A') + "</b>"
                    "</div></div>",
                    unsafe_allow_html=True
                )
                ca, cr, cf, _ = st.columns([1, 1, 1, 3])
                with ca:
                    if st.button("Approve", key="app_" + str(r['id']), use_container_width=True, type="primary"):
                        run_query("UPDATE blood_requests SET status='Approved' WHERE id=%s", (r['id'],), fetch=False)
                        stock = run_query("SELECT units_available FROM blood_stock WHERE blood_group=%s", (r['blood_group'],))
                        if stock and stock[0]['units_available'] >= r['units_needed']:
                            run_query(
                                "UPDATE blood_stock SET units_available=units_available-%s WHERE blood_group=%s",
                                (r['units_needed'], r['blood_group']), fetch=False
                            )
                        notify_patient_status(uid, r['id'], "Approved")
                        st.success("Approved! Patient notified.")
                        st.rerun()
                with cr:
                    if st.button("Reject", key="rej_" + str(r['id']), use_container_width=True):
                        run_query("UPDATE blood_requests SET status='Rejected' WHERE id=%s", (r['id'],), fetch=False)
                        notify_patient_status(uid, r['id'], "Rejected")
                        st.error("Rejected! Patient notified.")
                        st.rerun()
                with cf:
                    if st.button("Fulfill", key="ful_" + str(r['id']), use_container_width=True):
                        run_query("UPDATE blood_requests SET status='Fulfilled' WHERE id=%s", (r['id'],), fetch=False)
                        notify_patient_status(uid, r['id'], "Fulfilled")
                        st.info("Fulfilled! Patient notified.")
                        st.rerun()
            st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
        else:
            st.markdown("<div class=\"info-box\">No pending requests right now!</div>", unsafe_allow_html=True)

    # ── Student/Donor: I Can Donate section ──
    if role != "admin":
        donor_info = run_query("""
            SELECT s.blood_group, s.name, d.id AS donor_id
            FROM donors d
            JOIN students s ON d.student_id = s.id
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))

        if donor_info:
            donor_bg   = donor_info[0]['blood_group']
            donor_name = donor_info[0]['name']

            matching = [r for r in requests if r['blood_group'] == donor_bg and r['status'] == 'Pending']

            if matching:
                st.markdown(
                    "<div style=\"background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);"
                    "border-radius:14px;padding:1.2rem 1.4rem;margin-bottom:1rem;\">"
                    "<div style=\"color:#ef4444;font-weight:700;font-size:1rem;margin-bottom:5px;\">"
                    "Your blood group " + donor_bg + " is needed!</div>"
                    "<div style=\"color:rgba(255,255,255,0.65);font-size:0.88rem;\">"
                    + str(len(matching)) + " classmate(s) need your help!"
                    "</div></div>",
                    unsafe_allow_html=True
                )

                for r in matching:
                    # এই user নিজেই request করেছে কিনা check
                    is_requester = run_query("""
                        SELECT br.id FROM blood_requests br
                        JOIN patients p ON br.patient_id = p.id
                        JOIN students s ON p.student_id = s.id
                        JOIN users u ON s.user_id = u.id
                        WHERE u.id = %s AND br.id = %s
                    """, (uid, r['id']))

                    # Already volunteer করেছে কিনা check
                    already = run_query(
                        "SELECT id FROM notifications WHERE from_user_id=%s AND request_id=%s",
                        (uid, r['id'])
                    )

                    c_info, c_btn = st.columns([3, 1])
                    with c_info:
                        st.markdown(
                            "<div style=\"background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);"
                            "border-radius:10px;padding:0.8rem 1rem;\">"
                            "<span style=\"color:#fff;font-weight:600;\">" + str(r['name']) + "</span>"
                            "<span style=\"color:rgba(255,255,255,0.4);font-size:0.85rem;margin-left:8px;\">" + str(r['roll']) + "</span>"
                            "<span style=\"color:#ef4444;font-weight:700;margin-left:12px;\">" + str(r['blood_group']) + "</span>"
                            "<span style=\"color:rgba(255,255,255,0.5);font-size:0.85rem;margin-left:8px;\">"
                            + str(r['units_needed']) + " unit · " + str(r['required_date']) +
                            "</span></div>",
                            unsafe_allow_html=True
                        )
                    with c_btn:
                        if is_requester:
                            # নিজের request — button দেখাবে না
                            st.markdown(
                                "<div style=\"background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.08);"
                                "border-radius:10px;padding:0.6rem;text-align:center;"
                                "color:rgba(255,255,255,0.35);font-size:0.82rem;\">Your request</div>",
                                unsafe_allow_html=True
                            )
                        elif already:
                            # Already volunteer করেছে
                            st.markdown(
                                "<div style=\"background:rgba(34,197,94,0.15);border:1px solid rgba(34,197,94,0.3);"
                                "border-radius:10px;padding:0.6rem;text-align:center;"
                                "color:#22c55e;font-weight:600;font-size:0.85rem;\">Volunteered!</div>",
                                unsafe_allow_html=True
                            )
                        else:
                            # I Can Donate button
                            if st.button("I Can Donate", key="vol_" + str(r['id']), use_container_width=True, type="primary"):
                                admin = run_query("SELECT id FROM users WHERE role='admin' LIMIT 1")
                                admin_id = admin[0]['id'] if admin else 1

                                patient_user = run_query("""
                                    SELECT u.id FROM users u
                                    JOIN students s ON s.user_id = u.id
                                    JOIN patients p ON p.student_id = s.id
                                    JOIN blood_requests br ON br.patient_id = p.id
                                    WHERE br.id = %s
                                """, (r['id'],))

                                msg_admin = donor_name + " (" + donor_bg + ") volunteered to donate for " + str(r['name']) + "!"
                                msg_patient = "Great news! " + donor_name + " (" + donor_bg + ") has volunteered to donate for you. Admin will confirm soon."

                                run_query(
                                    "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
                                    (uid, admin_id, r['id'], msg_admin), fetch=False
                                )
                                if patient_user:
                                    run_query(
                                        "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
                                        (uid, patient_user[0]['id'], r['id'], msg_patient), fetch=False
                                    )
                                st.success("Admin and patient notified!")
                                st.rerun()

                st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

        # ── My Requests (student এর নিজের) ──
        if role != "admin":
            my_requests = run_query("""
                SELECT br.blood_group, br.units_needed, br.required_date, br.status
                FROM blood_requests br
                JOIN patients p ON br.patient_id = p.id
                JOIN students s ON p.student_id = s.id
                JOIN users u ON s.user_id = u.id
                WHERE u.id = %s
                ORDER BY br.request_date DESC
            """, (uid,))

            if my_requests:
                st.markdown('<div class="section-header">📋 My Requests</div>', unsafe_allow_html=True)
                rows_html = ""
                for r in my_requests:
                    rows_html += (
                            "<tr>"
                            "<td><b style=\"color:#ef4444;\">" + str(r['blood_group']) + "</b></td>"
                                                                                         "<td style=\"text-align:center;\">" + str(
                        r['units_needed']) + "</td>"
                                             "<td>" + str(r['required_date']) + "</td>"
                                                                                "<td>" + badge(r['status']) + "</td>"
                                                                                                              "</tr>"
                    )
                table_html = (
                        TABLE_STYLE +
                        "<table class=\"req-table\"><thead><tr>"
                        "<th>Blood Group</th><th style=\"text-align:center;\">Units</th>"
                        "<th>Required Date</th><th>Status</th>"
                        "</tr></thead><tbody>" + rows_html + "</tbody></table>"
                )
                st.markdown(table_html, unsafe_allow_html=True)
                st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

        # ── All requests table ──
        st.markdown('<div class="section-header">All Requests</div>', unsafe_allow_html=True)
    status_filter = st.selectbox("Filter by Status", ["All","Pending","Approved","Rejected","Fulfilled"])
    filtered = [r for r in requests if status_filter == "All" or r['status'] == status_filter]

    if filtered:
        rows_html = ""
        for r in filtered:
            rows_html += (
                "<tr>"
                "<td><b style=\"color:#ef4444;\">" + str(r['id']) + "</b></td>"
                "<td>" + str(r['name']) + "</td>"
                "<td style=\"color:rgba(255,255,255,0.55);\">" + str(r['roll']) + "</td>"
                "<td><b style=\"color:#ef4444;\">" + str(r['blood_group']) + "</b></td>"
                "<td style=\"text-align:center;\">" + str(r['units_needed']) + "</td>"
                "<td>" + str(r['required_date']) + "</td>"
                "<td>" + str(r['hospital'] or 'N/A') + "</td>"
                "<td>" + badge(r['status']) + "</td>"
                "</tr>"
            )
        table_html = (
            TABLE_STYLE +
            "<table class=\"req-table\"><thead><tr>"
            "<th>ID</th><th>Name</th><th>Roll</th><th>Blood Group</th>"
            "<th style=\"text-align:center;\">Units</th><th>Required Date</th>"
            "<th>Hospital</th><th>Status</th>"
            "</tr></thead><tbody>" + rows_html + "</tbody></table>"
        )
        st.markdown(table_html, unsafe_allow_html=True)
    else:
        st.warning("No requests found.")