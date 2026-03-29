import streamlit as st
from db import run_query
from views.table_helper import render_table

def show():
    st.markdown('<div class="page-title">🏥 <span>Patients</span></div>', unsafe_allow_html=True)

    patients = run_query("""
        SELECT s.name, s.roll, s.blood_group, s.phone, p.hospital, p.reason
        FROM patients p
        JOIN students s ON p.student_id = s.id
        ORDER BY s.name
    """)

    total = len(patients)
    st.markdown(
        "<div class='metric-card' style='max-width:200px;'>"
        "<div class='metric-icon'>🏥</div>"
        "<div class='metric-value'>" + str(total) + "</div>"
        "<div class='metric-label'>Total Patients</div>"
        "</div>",
        unsafe_allow_html=True
    )
    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    if patients:
        bg_colors = {
            'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
            'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
        }
        rows = []
        for p in patients:
            bg = str(p['blood_group'])
            color = bg_colors.get(bg, '#ef4444')
            bg_cell = "<b style='color:" + color + ";'>" + bg + "</b>"
            rows.append([
                str(p['name']),
                "<span style='color:rgba(255,255,255,0.55);'>" + str(p['roll']) + "</span>",
                bg_cell,
                str(p['phone']),
                str(p['hospital'] or 'N/A'),
                "<span style='color:rgba(255,255,255,0.65);'>" + str(p['reason'] or 'N/A') + "</span>",
            ])

        table_html = render_table(
            ["Name", "Roll", "Blood Group", "Phone", "Hospital", "Reason"],
            rows
        )
        st.markdown(table_html, unsafe_allow_html=True)
    else:
        st.info("No patients found.")