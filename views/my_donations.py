import streamlit as st
from db import run_query
from views.table_helper import render_table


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
    for col, icon, val, label in [
        (c1, "💉", total_donations, "Times Donated"),
        (c2, "🩸", total_units,     "Total Units Given"),
    ]:
        with col:
            st.markdown(
                "<div class=\"metric-card\">"
                "<div class=\"metric-icon\">" + icon + "</div>"
                "<div class=\"metric-value\">" + str(val) + "</div>"
                "<div class=\"metric-label\">" + label + "</div>"
                "</div>",
                unsafe_allow_html=True
            )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Eligibility Status ──
    st.markdown('<div class="section-header">⚙️ My Donation Status</div>', unsafe_allow_html=True)

    donor_status = run_query("""
        SELECT d.id, d.is_eligible FROM donors d
        JOIN students s ON d.student_id = s.id
        JOIN users u ON s.user_id = u.id
        WHERE u.id = %s
    """, (uid,))

    if donor_status:
        donor_id    = donor_status[0]['id']
        is_eligible = donor_status[0]['is_eligible']
        color       = "#22c55e" if is_eligible else "#ef4444"
        label       = "✅ Eligible" if is_eligible else "❌ Not Eligible"

        st.markdown(
            "<div style=\"background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);"
            "border-radius:12px;padding:1rem 1.2rem;margin-bottom:1rem;\">"
            "<span style=\"color:rgba(255,255,255,0.6);\">Current Status: </span>"
            "<b style=\"color:" + color + ";font-size:1rem;\">" + label + "</b>"
            "</div>",
            unsafe_allow_html=True
        )

        # selectbox + text_input আলাদা রাখো, form ব্যবহার না করে
        new_status = st.selectbox(
            "Update Status",
            ["Eligible", "Not Eligible"],
            index=0 if is_eligible else 1,
            key="elig_select_" + str(uid)
        )
        reason = st.text_input(
            "Reason",
            placeholder="e.g. Recent illness, Travelling, Low hemoglobin...",
            key="elig_reason_" + str(uid)
        )

        if st.button("💾 Update My Status", type="primary", key="elig_btn_" + str(uid)):
            if not reason.strip():
                st.error("⚠️ Reason is required!")
            else:
                new_val = True if new_status == "Eligible" else False
                run_query(
                    "UPDATE donors SET is_eligible=%s WHERE id=%s",
                    (new_val, donor_id), fetch=False
                )
                if new_val:
                    st.success("Status updated to Eligible! Reason: " + reason)
                else:
                    st.error("Status updated to Not Eligible. Reason: " + reason)
                st.rerun()

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    # ── Donation History ──
    if donations:
        bg_colors = {
            'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
            'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
        }
        rows = []
        for d in donations:
            bg    = str(d['blood_group'])
            color = bg_colors.get(bg, '#ef4444')
            rows.append([
                "<b style=\"color:" + color + ";font-size:1.1rem;\">" + bg + "</b>",
                "<b style=\"color:#22c55e;\">" + str(d['units']) + " unit</b>",
                str(d['donation_date']),
                "<span style=\"color:rgba(255,255,255,0.6);\">" + str(d['notes'] or '—') + "</span>",
            ])
        st.markdown('<div class="section-header">📋 Donation History</div>', unsafe_allow_html=True)
        st.markdown(render_table(
            ["Blood Group", "Units", "Date", "Notes"],
            rows
        ), unsafe_allow_html=True)
    else:
        st.markdown(
            "<div class=\"info-box\">💙 You haven't donated yet. Consider donating to help your classmates!</div>",
            unsafe_allow_html=True
        )