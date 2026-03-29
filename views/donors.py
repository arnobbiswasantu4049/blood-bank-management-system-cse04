import streamlit as st
from db import run_query
from views.table_helper import render_table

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

    total    = len(donors)
    eligible = sum(1 for d in donors if d['status'] == 'Eligible')
    donated  = sum(1 for d in donors if d['total_donations'] > 0)

    c1, c2, c3 = st.columns(3)
    for col, icon, val, label in [
        (c1, "💉", total,    "Total Donors"),
        (c2, "✅", eligible, "Eligible Now"),
        (c3, "🩸", donated,  "Have Donated"),
    ]:
        with col:
            st.markdown(
                "<div class='metric-card'>"
                "<div class='metric-icon'>" + icon + "</div>"
                "<div class='metric-value'>" + str(val) + "</div>"
                "<div class='metric-label'>" + label + "</div>"
                "</div>",
                unsafe_allow_html=True
            )

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    bg_filter = st.selectbox("Filter by Blood Group", ["All","A+","A-","B+","B-","AB+","AB-","O+","O-"])

    bg_colors = {
        'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
        'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
    }

    if donors:
        filtered = donors if bg_filter == "All" else [d for d in donors if d['blood_group'] == bg_filter]

        st.markdown(
            "<div class='section-header'>Showing " + str(len(filtered)) + " donors</div>",
            unsafe_allow_html=True
        )

        rows = []
        for d in filtered:
            bg = str(d['blood_group'])
            color = bg_colors.get(bg, '#ef4444')
            bg_cell = "<b style='color:" + color + ";'>" + bg + "</b>"

            donations = int(d['total_donations'])
            don_cell = (
                "<span style='color:#22c55e;font-weight:700;'>" + str(donations) + " times</span>"
                if donations > 0 else
                "<span style='color:rgba(255,255,255,0.35);'>Never</span>"
            )

            last = str(d['last_donation_date']) if d['last_donation_date'] else "<span style='color:rgba(255,255,255,0.35);'>N/A</span>"

            status = str(d['status'])
            if status == 'Eligible':
                status_cell = "<span style='background:#22c55e;color:#000;padding:3px 12px;border-radius:20px;font-size:0.78rem;font-weight:700;'>✅ Eligible</span>"
            else:
                status_cell = "<span style='background:#ef4444;color:#fff;padding:3px 12px;border-radius:20px;font-size:0.78rem;font-weight:700;'>❌ Not Eligible</span>"

            rows.append([
                str(d['name']),
                "<span style='color:rgba(255,255,255,0.55);'>" + str(d['roll']) + "</span>",
                bg_cell,
                str(d['phone']),
                don_cell,
                last,
                status_cell,
            ])

        table_html = render_table(
            ["Name", "Roll", "Blood Group", "Phone", "Donations", "Last Donation", "Status"],
            rows
        )
        st.markdown(table_html, unsafe_allow_html=True)

        # ── Eligibility Update ──
        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-header">⚙️ Update Donor Eligibility</div>', unsafe_allow_html=True)

        all_donors_list = run_query("""
            SELECT d.id, s.name, s.roll, s.blood_group,
                   d.is_eligible
            FROM donors d
            JOIN students s ON d.student_id = s.id
            ORDER BY s.name
        """)

        if all_donors_list:
            donor_map = {
                str(d['name']) + " (" + str(d['roll']) + ") — " + str(d['blood_group']): d
                for d in all_donors_list
            }
            with st.form("eligibility_form"):
                col1, col2 = st.columns([3, 1])
                with col1:
                    selected_donor = st.selectbox("Select Donor", list(donor_map.keys()))
                with col2:
                    current = donor_map[selected_donor]['is_eligible']
                    new_status = st.selectbox(
                        "Status",
                        ["Eligible", "Not Eligible"],
                        index=0 if current else 1
                    )
                reason = st.text_input("Reason (optional)",
                                       placeholder="e.g. Recent illness, Travel abroad, Low hemoglobin...")
                submitted = st.form_submit_button("💾 Update Status", type="primary", use_container_width=True)

                if submitted:
                    donor_id = donor_map[selected_donor]['id']
                    is_eligible = True if new_status == "Eligible" else False
                    run_query(
                        "UPDATE donors SET is_eligible=%s WHERE id=%s",
                        (is_eligible, donor_id), fetch=False
                    )
                    if is_eligible:
                        st.success(str(donor_map[selected_donor]['name']) + " is now marked as Eligible!")
                    else:
                        st.error(str(donor_map[selected_donor]['name']) + " marked as Not Eligible. " + (
                            reason if reason else ""))
                    st.rerun()

    # ── Add new donation ──
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-header">➕ Record New Donation</div>', unsafe_allow_html=True)

    all_donors = run_query("""
        SELECT d.id, s.name, s.roll, s.blood_group
        FROM donors d JOIN students s ON d.student_id = s.id
        WHERE d.is_eligible = TRUE
    """)

    if all_donors:
        donor_options = {
            str(d['name']) + " (" + str(d['roll']) + ") — " + str(d['blood_group']): d['id']
            for d in all_donors
        }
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
                    SELECT s.blood_group FROM donors d
                    JOIN students s ON d.student_id = s.id WHERE d.id = %s
                """, (donor_id,))
                bg = bg_query[0]['blood_group']
                run_query(
                    "INSERT INTO donations (donor_id, blood_group, units, donation_date, notes) VALUES (%s,%s,%s,%s,%s)",
                    (donor_id, bg, units, date, notes), fetch=False
                )
                run_query(
                    "UPDATE blood_stock SET units_available=units_available+%s WHERE blood_group=%s",
                    (units, bg), fetch=False
                )
                run_query(
                    "UPDATE donors SET total_donations=total_donations+1, last_donation_date=%s WHERE id=%s",
                    (date, donor_id), fetch=False
                )
                st.success("✅ Donation saved! Blood stock updated for " + bg + ".")
                st.rerun()