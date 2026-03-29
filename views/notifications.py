import streamlit as st
from db import run_query


def show():
    uid  = st.session_state.user_id
    role = st.session_state.role

    st.markdown('<div class="page-title">🔔 <span>Notifications</span></div>', unsafe_allow_html=True)

    # Unread count
    unread_now = run_query(
        "SELECT COUNT(*) AS c FROM notifications WHERE to_user_id=%s AND is_read=FALSE",
        (uid,)
    )
    unread_c = unread_now[0]['c'] if unread_now else 0

    if unread_c > 0:
        st.markdown(
            "<div style=\"background:rgba(239,68,68,0.15);border:1px solid rgba(239,68,68,0.4);"
            "border-radius:14px;padding:1rem 1.4rem;margin-bottom:1rem;\">"
            "<div style=\"font-size:1.1rem;font-weight:700;color:#ef4444;\">"
            "🔴 " + str(unread_c) + " new notification(s)!</div>"
            "<div style=\"color:rgba(255,255,255,0.6);font-size:0.85rem;margin-top:4px;\">"
            "Someone needs your help or your request has been updated.</div>"
            "</div>",
            unsafe_allow_html=True
        )

    # Blood group সরাসরি students table থেকে বের করো (সব role এর জন্য)
    donor_bg   = None
    donor_name = None
    if role != "admin":
        info = run_query("""
            SELECT s.blood_group, s.name
            FROM students s
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))
        if info:
            donor_bg   = info[0]['blood_group']
            donor_name = info[0]['name']

    # সব notifications fetch
    notifs = run_query("""
        SELECT n.id, n.message, n.is_read, n.created_at,
               n.request_id, n.from_user_id,
               s.name AS from_name,
               br.blood_group AS req_blood_group,
               br.status AS req_status
        FROM notifications n
        JOIN users u ON n.from_user_id = u.id
        LEFT JOIN students s ON s.user_id = u.id
        LEFT JOIN blood_requests br ON br.id = n.request_id
        WHERE n.to_user_id = %s
        ORDER BY n.created_at DESC
    """, (uid,))

    unread = [n for n in notifs if not n['is_read']] if notifs else []
    read   = [n for n in notifs if n['is_read']]     if notifs else []

    # Stats
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            "<div class=\"metric-card\" style=\"border-color:#ef444444;\">"
            "<div class=\"metric-icon\">🔴</div>"
            "<div class=\"metric-value\">" + str(len(unread)) + "</div>"
            "<div class=\"metric-label\">Unread</div>"
            "</div>",
            unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            "<div class=\"metric-card\">"
            "<div class=\"metric-icon\">✅</div>"
            "<div class=\"metric-value\">" + str(len(read)) + "</div>"
            "<div class=\"metric-label\">Read</div>"
            "</div>",
            unsafe_allow_html=True
        )

    if unread:
        if st.button("✅ Mark all as read", type="primary"):
            run_query(
                "UPDATE notifications SET is_read=TRUE WHERE to_user_id=%s",
                (uid,), fetch=False
            )
            st.rerun()

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    if not notifs:
        st.markdown(
            "<div class=\"info-box\">🔔 No notifications yet!</div>",
            unsafe_allow_html=True
        )
        return

    # ── Unread notifications ──
    if unread:
        st.markdown('<div class="section-header">🔴 New Notifications</div>', unsafe_allow_html=True)
        for n in unread:
            from_name  = str(n['from_name']) if n['from_name'] else "System"
            time_str   = str(n['created_at'])[:16]
            req_bg     = n['req_blood_group']
            req_status = n['req_status']
            request_id = n['request_id']

            # Blood group match + Pending + admin না হলে button দেখাবে
            is_match = (
                role != "admin" and
                donor_bg is not None and
                req_bg == donor_bg and
                req_status == 'Pending'
            )

            # নিজেই request করেছে কিনা check
            is_requester = False
            if is_match and request_id:
                req_check = run_query("""
                    SELECT br.id FROM blood_requests br
                    JOIN patients p ON br.patient_id = p.id
                    JOIN students s ON p.student_id = s.id
                    JOIN users u ON s.user_id = u.id
                    WHERE u.id = %s AND br.id = %s
                """, (uid, request_id))
                is_requester = bool(req_check)

            # Already volunteer করেছে কিনা
            already = False
            if is_match and not is_requester and request_id:
                already_q = run_query(
                    "SELECT id FROM notifications WHERE from_user_id=%s AND request_id=%s AND to_user_id != %s LIMIT 1",
                    (uid, request_id, uid)
                )
                already = bool(already_q)

            # Blood group badge
            bg_badge = ""
            if req_bg:
                bg_colors = {
                    'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
                    'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
                }
                color = bg_colors.get(req_bg, '#ef4444')
                bg_badge = (
                    " <span style=\"background:" + color + ";color:#000;padding:2px 10px;"
                    "border-radius:20px;font-size:0.75rem;font-weight:700;\">"
                    + req_bg + "</span>"
                )

            st.markdown(
                "<div style=\"background:rgba(239,68,68,0.1);border:1px solid rgba(239,68,68,0.3);"
                "border-radius:12px;padding:1rem 1.2rem;margin-bottom:0.7rem;\">"
                "<div style=\"display:flex;justify-content:space-between;align-items:flex-start;\">"
                "<div style=\"flex:1;\">"
                "<div style=\"color:#fff;font-size:0.95rem;margin-bottom:4px;\">"
                + str(n['message']) + bg_badge +
                "</div>"
                "<div style=\"color:rgba(255,255,255,0.4);font-size:0.8rem;\">From: " + from_name + " · " + time_str + "</div>"
                "</div>"
                "<span style=\"background:#ef4444;color:#fff;padding:2px 10px;"
                "border-radius:20px;font-size:0.72rem;font-weight:700;margin-left:10px;\">NEW</span>"
                "</div></div>",
                unsafe_allow_html=True
            )

            # Button logic
            if is_match and not is_requester:
                if already:
                    st.markdown(
                        "<div style=\"background:rgba(34,197,94,0.12);border:1px solid rgba(34,197,94,0.3);"
                        "border-radius:10px;padding:0.6rem 1rem;margin-bottom:0.8rem;margin-top:-0.3rem;"
                        "color:#22c55e;font-weight:600;font-size:0.88rem;\">✅ You already volunteered!</div>",
                        unsafe_allow_html=True
                    )
                else:
                    col1, col2 = st.columns([1, 4])
                    with col1:
                        if st.button("🩸 I Can Donate", key="donate_notif_" + str(n['id']), type="primary", use_container_width=True):
                            admin = run_query("SELECT id FROM users WHERE role='admin' LIMIT 1")
                            admin_id = admin[0]['id'] if admin else 1

                            patient_user = run_query("""
                                SELECT u.id FROM users u
                                JOIN students s ON s.user_id = u.id
                                JOIN patients p ON p.student_id = s.id
                                JOIN blood_requests br ON br.patient_id = p.id
                                WHERE br.id = %s
                            """, (request_id,))

                            msg_admin = str(donor_name) + " (" + str(donor_bg) + ") volunteered to donate! Please confirm."
                            msg_patient = "Great news! " + str(donor_name) + " (" + str(donor_bg) + ") has volunteered to donate for you. Admin will confirm soon."

                            run_query(
                                "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
                                (uid, admin_id, request_id, msg_admin), fetch=False
                            )
                            if patient_user:
                                run_query(
                                    "INSERT INTO notifications (from_user_id, to_user_id, request_id, message) VALUES (%s,%s,%s,%s)",
                                    (uid, patient_user[0]['id'], request_id, msg_patient), fetch=False
                                )
                            run_query(
                                "UPDATE notifications SET is_read=TRUE WHERE id=%s",
                                (n['id'],), fetch=False
                            )
                            st.success("Admin and patient notified! Thank you!")
                            st.rerun()

    # ── Read notifications ──
    if read:
        st.markdown('<div class="section-header">📭 Earlier</div>', unsafe_allow_html=True)
        for n in read:
            from_name = str(n['from_name']) if n['from_name'] else "System"
            time_str  = str(n['created_at'])[:16]
            req_bg    = n['req_blood_group']

            bg_badge = ""
            if req_bg:
                bg_colors = {
                    'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
                    'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
                }
                color = bg_colors.get(req_bg, '#ef4444')
                bg_badge = (
                    " <span style=\"background:" + color + ";color:#000;padding:2px 10px;"
                    "border-radius:20px;font-size:0.75rem;font-weight:700;\">"
                    + req_bg + "</span>"
                )

            st.markdown(
                "<div style=\"background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.07);"
                "border-radius:12px;padding:1rem 1.2rem;margin-bottom:0.7rem;\">"
                "<div style=\"color:rgba(255,255,255,0.7);font-size:0.92rem;margin-bottom:4px;\">"
                + str(n['message']) + bg_badge +
                "</div>"
                "<div style=\"color:rgba(255,255,255,0.35);font-size:0.8rem;\">From: " + from_name + " · " + time_str + "</div>"
                "</div>",
                unsafe_allow_html=True
            )