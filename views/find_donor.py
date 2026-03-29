import streamlit as st
from db import run_query
from views.table_helper import render_table

def show():
    st.markdown('<div class="page-title">🔍 <span>Find Donor</span></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-header">Search by Blood Group</div>', unsafe_allow_html=True)

    bg = st.selectbox("Select Blood Group", ["A+","A-","B+","B-","AB+","AB-","O+","O-"])

    if st.button("🔍 Search Donors", type="primary", use_container_width=False):
        donors = run_query("""
            SELECT s.name, s.roll, s.phone, s.address,
                   d.last_donation_date, d.total_donations
            FROM donors d
            JOIN students s ON d.student_id = s.id
            WHERE s.blood_group = %s AND d.is_eligible = TRUE
            ORDER BY d.total_donations DESC
        """, (bg,))

        stock = run_query("SELECT units_available FROM blood_stock WHERE blood_group=%s", (bg,))
        units = stock[0]['units_available'] if stock else 0

        bg_colors = {
            'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
            'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
        }
        color = bg_colors.get(bg, '#ef4444')
        stock_color = "#ef4444" if units == 0 else "#f97316" if units <= 2 else "#22c55e"

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                "<div class='metric-card' style='border-color:" + stock_color + "55;'>"
                "<div style='font-size:2.2rem;font-weight:800;color:" + color + ";'>" + bg + "</div>"
                "<div style='font-size:1.6rem;font-weight:700;color:#fff;'>" + str(units) + " units</div>"
                "<div class='metric-label'>In Stock</div>"
                "</div>",
                unsafe_allow_html=True
            )
        with c2:
            st.markdown(
                "<div class='metric-card'>"
                "<div class='metric-icon'>💉</div>"
                "<div class='metric-value'>" + str(len(donors) if donors else 0) + "</div>"
                "<div class='metric-label'>Eligible Donors Found</div>"
                "</div>",
                unsafe_allow_html=True
            )

        st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

        if donors:
            st.markdown(
                "<div class='section-header'>💉 Available " + bg + " Donors</div>",
                unsafe_allow_html=True
            )
            rows = []
            for d in donors:
                donations = int(d['total_donations'])
                don_cell = (
                    "<span style='color:#22c55e;font-weight:700;'>" + str(donations) + "x</span>"
                    if donations > 0 else
                    "<span style='color:rgba(255,255,255,0.35);'>New</span>"
                )
                last = str(d['last_donation_date']) if d['last_donation_date'] else "<span style='color:rgba(255,255,255,0.35);'>N/A</span>"
                rows.append([
                    str(d['name']),
                    "<span style='color:rgba(255,255,255,0.55);'>" + str(d['roll']) + "</span>",
                    "<b style='color:#22c55e;'>" + str(d['phone']) + "</b>",
                    "<span style='color:rgba(255,255,255,0.6);'>" + str(d['address']) + "</span>",
                    last,
                    don_cell,
                ])

            table_html = render_table(
                ["Name", "Roll", "Phone", "Address", "Last Donation", "Donations"],
                rows
            )
            st.markdown(table_html, unsafe_allow_html=True)
        else:
            st.markdown(
                "<div class='info-box'>⚠️ No eligible donors found for " + bg + ". Please contact admin.</div>",
                unsafe_allow_html=True
            )