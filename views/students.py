import streamlit as st
from db import run_query
from views.table_helper import render_table

def show():
    st.markdown('<div class="page-title">👥 <span>All Students</span></div>', unsafe_allow_html=True)

    # ── Search & Filter ──
    c1, c2, c3 = st.columns([2, 1, 1])
    with c1:
        search = st.text_input("🔍 Search by name or roll", placeholder="e.g. Rafi or CS 2304001")
    with c2:
        bg_filter = st.selectbox("Blood Group", ["All","A+","A-","B+","B-","AB+","AB-","O+","O-"])
    with c3:
        gender_filter = st.selectbox("Gender", ["All","Male","Female"])

    query = "SELECT name, roll, age, gender, blood_group, phone, address FROM students WHERE 1=1"
    params = []
    if search:
        query += " AND (name LIKE %s OR roll LIKE %s)"
        params += ["%" + search + "%", "%" + search + "%"]
    if bg_filter != "All":
        query += " AND blood_group = %s"
        params.append(bg_filter)
    if gender_filter != "All":
        query += " AND gender = %s"
        params.append(gender_filter)
    query += " ORDER BY roll"

    students = run_query(query, tuple(params))

    # ── Stats ──
    total  = run_query("SELECT COUNT(*) AS c FROM students")[0]['c']
    male   = run_query("SELECT COUNT(*) AS c FROM students WHERE gender='Male'")[0]['c']
    female = run_query("SELECT COUNT(*) AS c FROM students WHERE gender='Female'")[0]['c']

    c1, c2, c3 = st.columns(3)
    for col, icon, val, label in [
        (c1, "👥", total,  "Total Students"),
        (c2, "👨", male,   "Male"),
        (c3, "👩", female, "Female"),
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

    if students:
        st.markdown(
            "<div class='section-header'>Showing " + str(len(students)) + " students</div>",
            unsafe_allow_html=True
        )

        bg_colors = {
            'A+':'#ef4444','A-':'#f97316','B+':'#3b82f6','B-':'#8b5cf6',
            'AB+':'#22c55e','AB-':'#14b8a6','O+':'#eab308','O-':'#ec4899'
        }
        gender_icon = {'Male': '👨', 'Female': '👩'}

        rows = []
        for s in students:
            bg = str(s['blood_group'])
            color = bg_colors.get(bg, '#ef4444')
            bg_cell = "<b style='color:" + color + ";font-size:1rem;'>" + bg + "</b>"
            g_cell = gender_icon.get(str(s['gender']), '') + " " + str(s['gender'])
            rows.append([
                str(s['name']),
                "<span style='color:rgba(255,255,255,0.55);'>" + str(s['roll']) + "</span>",
                str(s['age']),
                g_cell,
                bg_cell,
                str(s['phone']),
                "<span style='color:rgba(255,255,255,0.6);'>" + str(s['address']) + "</span>",
            ])

        table_html = render_table(
            ["Name", "Roll", "Age", "Gender", "Blood Group", "Phone", "Address"],
            rows
        )
        st.markdown(table_html, unsafe_allow_html=True)
    else:
        st.warning("No students found.")