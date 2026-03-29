import streamlit as st
from styles import load_css
from db import run_query

st.set_page_config(
    page_title="Blood Bank | CSE Dept",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items=None
)

st.markdown(load_css(), unsafe_allow_html=True)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ════════════════════════════════
#  LOGIN PAGE
# ════════════════════════════════
def login_page():
    st.markdown("""
        <div class="login-card">
            <span class="blood-icon">🩸</span>
            <div class="login-title">Blood Bank Management System</div>
            <div class="login-badge">CSE — 04 Batch</div>
            <div class="login-institute">National Institute of Textile Engineering & Research</div>
            <div class="login-divider"></div>
        </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.5, 1])
    with col2:
        with st.form("login_form"):
            st.markdown('<br>', unsafe_allow_html=True)
            username = st.text_input("👤  Username", placeholder="Enter username")
            password = st.text_input("🔒  Password", type="password", placeholder="Enter password")
            st.markdown('<br>', unsafe_allow_html=True)
            submit = st.form_submit_button("Login →", use_container_width=True, type="primary")

        if submit:
            users = run_query(
                "SELECT * FROM users WHERE username=%s AND password=%s",
                (username, password)
            )
            if users:
                u = users[0]
                st.session_state.logged_in = True
                st.session_state.user_id   = u['id']
                st.session_state.username  = u['username']
                st.session_state.role      = u['role']
                st.success("Welcome! 🎉")
                st.rerun()
            else:
                st.error("❌ Invalid username or password!")


# ════════════════════════════════
#  SIDEBAR
# ════════════════════════════════
def sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 1.2rem 0 0.5rem;'>
            <div style='font-size:2.8rem;'>🩸</div>
            <div style='color:#ef4444; font-size:1.2rem; font-weight:700;'>Blood Bank</div>
            <div style='color:rgba(255,255,255,0.4); font-size:0.78rem;'>CSE Dept</div>
        </div>
        <hr style='border-color:rgba(220,38,38,0.3); margin:0.8rem 0;'>
        """, unsafe_allow_html=True)

        role = st.session_state.role
        uid  = st.session_state.user_id

        # Real নাম fetch
        name_query = run_query("""
            SELECT s.name FROM students s
            JOIN users u ON s.user_id = u.id
            WHERE u.id = %s
        """, (uid,))
        display_name = name_query[0]['name'] if name_query else st.session_state.username

        # Unread notification count
        unread_count = run_query(
            "SELECT COUNT(*) AS c FROM notifications WHERE to_user_id=%s AND is_read=FALSE",
            (uid,)
        )
        unread = unread_count[0]['c'] if unread_count else 0

        # Dynamic role label based on activity
        if role == "admin":
            role_label = "Admin"
        else:
            is_donor = run_query("""
                SELECT d.id FROM donors d
                JOIN students s ON d.student_id = s.id
                JOIN users u ON s.user_id = u.id
                WHERE u.id = %s AND d.total_donations > 0
            """, (uid,))
            is_patient = run_query("""
                SELECT br.id FROM blood_requests br
                JOIN patients p ON br.patient_id = p.id
                JOIN students s ON p.student_id = s.id
                JOIN users u ON s.user_id = u.id
                WHERE u.id = %s
            """, (uid,))

            if is_donor and is_patient:
                role_label = "Donor & Patient"
            elif is_donor:
                role_label = "Donor"
            elif is_patient:
                role_label = "Patient"
            else:
                role_label = "Student"

        st.markdown(
            "<div style='background:rgba(220,38,38,0.12);border:1px solid rgba(220,38,38,0.3);"
            "border-radius:10px;padding:0.7rem 1rem;margin-bottom:1rem;'>"
            "<div style='color:#fff;font-weight:600;'>👤 " + display_name + "</div>"
            "<div style='color:rgba(255,255,255,0.45);font-size:0.8rem;'>" + role_label + "</div>"
            "</div>",
            unsafe_allow_html=True
        )

        # Notification bell
        bell_label = "🔔  Notifications"
        if unread > 0:
            bell_label = "🔴  Notifications  (" + str(unread) + " new)"

        if st.button(bell_label, key="nav_notif", use_container_width=True):
            st.session_state.page = "Notifications"

        st.markdown('<hr style="border-color:rgba(220,38,38,0.15);margin:0.3rem 0;">', unsafe_allow_html=True)

        # Navigation
        if role == "admin":
            nav_items = [
                "🏠  Dashboard",
                "🩸  Blood Stock",
                "👥  All Students",
                "💉  Donors",
                "🏥  Patients",
                "📋  Blood Requests",
                "📊  Reports & Charts",
                "⚙️  Manage Donations",
            ]
        else:
            nav_items = [
                "🏠  Dashboard",
                "🩸  Blood Stock",
                "💉  My Donations",
                "📋  Blood Requests",
                "🔍  Find Donor",
            ]

        for item in nav_items:
            label = item.split("  ")[1].strip()
            if st.button(item, key="nav_" + item, use_container_width=True):
                st.session_state.page = label

        st.markdown('<hr style="border-color:rgba(220,38,38,0.3);">', unsafe_allow_html=True)
        if st.button("🚪  Logout", use_container_width=True):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

# ── Sidebar footer ──
        st.markdown("""
        <div style="margin-top:1.5rem;padding:0.8rem;text-align:center;
            border-top:1px solid rgba(220,38,38,0.2);">
            <div style="color:rgba(255,255,255,0.3);font-size:0.7rem;
                letter-spacing:0.08em;margin-bottom:4px;">✨ DEVELOPED BY</div>
            <div style="color:#fca5a5;font-size:0.85rem;font-weight:700;
                margin-bottom:3px;">Arnob Biswas Antu</div>
            <div style="color:rgba(255,255,255,0.25);font-size:0.7rem;
                letter-spacing:0.05em;">NITER · CSE · Batch 04</div>
            <div style="margin-top:5px;">
                <a href="mailto:arnobbiswasantuncs13@gmail.com"
                   style="color:rgba(239,68,68,0.6);font-size:0.68rem;
                   text-decoration:none;letter-spacing:0.03em;">
                   📧 arnobbiswasantuncs13@gmail.com
                </a>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ════════════════════════════════
#  PAGE ROUTER
# ════════════════════════════════
def main():
    if not st.session_state.logged_in:
        login_page()
        return

    sidebar()
    page = st.session_state.page
    role = st.session_state.role

    if page == "Notifications":
        from views.notifications import show
        show()
    elif page == "Dashboard":
        from views.dashboard import show
        show()
    elif page == "Blood Stock":
        from views.stock import show
        show()
    elif page == "All Students" and role == "admin":
        from views.students import show
        show()
    elif page == "Donors" and role == "admin":
        from views.donors import show
        show()
    elif page == "Patients" and role == "admin":
        from views.patients import show
        show()
    elif page == "Blood Requests":
        from views.requests import show
        show()
    elif page == "My Requests":
        from views.requests import show
        show()
    elif page == "Reports & Charts":
        from views.reports import show
        show()
    elif page == "Manage Donations":
        from views.donations import show
        show()
    elif page == "My Donations":
        from views.my_donations import show
        show()
    elif page == "Find Donor":
        from views.find_donor import show
        show()
    else:
        from views.dashboard import show
        show()


if __name__ == "__main__":
    main()