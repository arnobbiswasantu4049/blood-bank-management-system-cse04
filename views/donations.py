import streamlit as st
from db import run_query
from views.table_helper import render_table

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

    total = len(donations)
    total_units = sum(d['units'] for d in donations) if donations else 0

    c1, c2 = st.columns(2)
    for col, icon, val, label in [
        (c1, "📋", total,       "Total Records"),
        (c2, "🩸", total_units, "Total Units Donated"),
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

    if donations:
        bg_colors = {
            'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
            'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
        }
        rows = []
        for d in donations:
            bg = str(d['blood_group'])
            color = bg_colors.get(bg, '#ef4444')
            bg_cell = "<b style='color:" + color + ";'>" + bg + "</b>"
            rows.append([
                str(d['name']),
                "<span style='color:rgba(255,255,255,0.55);'>" + str(d['roll']) + "</span>",
                bg_cell,
                "<b style='color:#22c55e;'>" + str(d['units']) + "</b>",
                str(d['donation_date']),
                "<span style='color:rgba(255,255,255,0.6);'>" + str(d['notes'] or '—') + "</span>",
            ])

        table_html = render_table(
            ["Name", "Roll", "Blood Group", "Units", "Date", "Notes"],
            rows
        )
        st.markdown(table_html, unsafe_allow_html=True)
    else:
        st.info("No donation records yet.")