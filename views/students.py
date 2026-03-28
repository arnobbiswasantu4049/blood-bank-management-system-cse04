import streamlit as st
import pandas as pd
from db import run_query

def show():
    st.markdown('<div class="page-title">👥 <span>All Students</span></div>', unsafe_allow_html=True)

    # ── Search & Filter ──
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        search = st.text_input("🔍 Search by name or roll", placeholder="e.g. Rafi or CS 2304001")
    with col2:
        bg_filter = st.selectbox("Blood Group", ["All", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"])
    with col3:
        gender_filter = st.selectbox("Gender", ["All", "Male", "Female"])

    # ── Build query ──
    query = "SELECT name, roll, age, gender, blood_group, phone, address FROM students WHERE 1=1"
    params = []

    if search:
        query += " AND (name LIKE %s OR roll LIKE %s)"
        params += [f"%{search}%", f"%{search}%"]
    if bg_filter != "All":
        query += " AND blood_group = %s"
        params.append(bg_filter)
    if gender_filter != "All":
        query += " AND gender = %s"
        params.append(gender_filter)

    query += " ORDER BY roll"
    students = run_query(query, tuple(params))

    # ── Stats ──
    total = run_query("SELECT COUNT(*) AS c FROM students")[0]['c']
    male  = run_query("SELECT COUNT(*) AS c FROM students WHERE gender='Male'")[0]['c']
    female= run_query("SELECT COUNT(*) AS c FROM students WHERE gender='Female'")[0]['c']

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{total}</div><div class="metric-label">Total Students</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{male}</div><div class="metric-label">Male</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown(f'<div class="metric-card"><div class="metric-value">{female}</div><div class="metric-label">Female</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="red-divider"></div>', unsafe_allow_html=True)

    if students:
        df = pd.DataFrame(students)
        df.columns = ['Name', 'Roll', 'Age', 'Gender', 'Blood Group', 'Phone', 'Address']
        st.markdown(f'<div class="section-header">Showing {len(df)} students</div>', unsafe_allow_html=True)
        st.dataframe(df, use_container_width=True, hide_index=True, height=480)
    else:
        st.warning("No students found with the selected filters.")