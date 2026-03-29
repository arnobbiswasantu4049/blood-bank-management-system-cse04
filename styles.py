def load_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

* { font-family: 'Poppins', sans-serif !important; }

/* ── Animations ── */
@keyframes fadeInDown {
    from { opacity: 0; transform: translateY(-30px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes slideInLeft {
    from { opacity: 0; transform: translateX(-40px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes heartbeat {
    0%,100% { transform: scale(1); }
    14%      { transform: scale(1.3); }
    28%      { transform: scale(1); }
    42%      { transform: scale(1.3); }
    70%      { transform: scale(1); }
}
@keyframes shimmer {
    0%   { background-position: -200% center; }
    100% { background-position: 200% center; }
}
@keyframes dropIn {
    from { opacity: 0; transform: translateY(-20px) scale(0.95); }
    to   { opacity: 1; transform: translateY(0) scale(1); }
}

/* ── Hide Streamlit defaults ── */
#MainMenu, footer { visibility: hidden; }
.block-container { padding-top: 1rem !important; }
[data-testid="stHeader"] { display: none !important; }
[data-testid="stDecoration"] { display: none !important; }
[data-testid="InputInstructions"] { display: none !important; }
small[data-testid="InputInstructions"] { display: none !important; }

/* ── Main background ── */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* ── Login Card ── */
.login-card {
    background: linear-gradient(145deg, rgba(220,38,38,0.08), rgba(255,255,255,0.04));
    backdrop-filter: blur(20px);
    border: 1px solid rgba(220,38,38,0.25);
    border-radius: 24px;
    padding: 3rem 2.5rem;
    max-width: 440px;
    margin: 4rem auto;
    animation: fadeInDown 0.8s ease;
    box-shadow: 0 25px 60px rgba(0,0,0,0.5), 0 0 40px rgba(220,38,38,0.08);
}
.login-title {
    font-size: 2.2rem;
    font-weight: 700;
    text-align: center;
    background: linear-gradient(135deg, #fff, #fca5a5);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.login-sub {
    text-align: center;
    color: rgba(255,255,255,0.45);
    margin-bottom: 2rem;
    font-size: 0.9rem;
    letter-spacing: 0.05em;
}
.login-title {
    font-size: 2.2rem;
    font-weight: 700;
    text-align: center;
    color: #fff;
    margin-bottom: 0.3rem;
}
.login-sub {
    text-align: center;
    color: rgba(255,255,255,0.55);
    margin-bottom: 2rem;
    font-size: 0.95rem;
}
.blood-icon {
    font-size: 3.5rem;
    text-align: center;
    display: block;
    margin-bottom: 1rem;
    animation: heartbeat 2s infinite;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a0a0a 0%, #2d0f0f 50%, #1a0a0a 100%) !important;
    border-right: 1px solid rgba(220,38,38,0.3);
    transition: all 0.3s ease !important;
}
[data-testid="stSidebar"] > div:first-child {
    height: 100vh !important;
    overflow-y: auto !important;
    overflow-x: hidden !important;
    padding-top: 0 !important;
    padding-bottom: 1rem !important;
}
[data-testid="stSidebar"] > div:first-child::-webkit-scrollbar {
    width: 3px;
}
[data-testid="stSidebar"] > div:first-child::-webkit-scrollbar-thumb {
    background: rgba(239,68,68,0.3);
    border-radius: 10px;
}

/* ── Sidebar buttons ── */
[data-testid="stSidebar"] .stButton button {
    width: 100% !important;
    text-align: left !important;
    background: transparent !important;
    color: rgba(255,255,255,0.75) !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 1rem !important;
    font-size: 0.92rem !important;
    letter-spacing: 0.02em !important;
    transition: all 0.25s ease !important;
    margin: 2px 0 !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(220,38,38,0.2) !important;
    color: #fff !important;
    transform: translateX(6px) !important;
    padding-left: 1.3rem !important;
}

/* ── Sidebar collapse button ── */
[data-testid="stSidebarCollapseButton"] {
    visibility: visible !important;
    opacity: 1 !important;
    background: rgba(239,68,68,0.2) !important;
    border-radius: 50% !important;
    border: 1px solid rgba(239,68,68,0.3) !important;
}
[data-testid="stSidebarCollapseButton"]:hover {
    background: rgba(239,68,68,0.45) !important;
}
[data-testid="stSidebarCollapseButton"] svg {
    display: block !important;
    fill: rgba(255,255,255,0.8) !important;
}

/* ── Page title ── */
.page-title {
    font-size: 2rem;
    font-weight: 700;
    color: #fff;
    animation: fadeInDown 0.6s ease;
    margin-bottom: 1.5rem;
}
.page-title span { color: #ef4444; }

/* ── Metric cards ── */
.metric-card {
    background: rgba(255,255,255,0.06);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.4rem 1.6rem;
    text-align: center;
    animation: dropIn 0.5s ease;
    transition: transform 0.3s, box-shadow 0.3s;
    cursor: default;
    margin-bottom: 0.5rem;
}
.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 40px rgba(220,38,38,0.25);
}
.metric-value {
    font-size: 2.4rem;
    font-weight: 700;
    color: #ef4444;
}
.metric-label {
    font-size: 0.78rem;
    color: rgba(255,255,255,0.55);
    margin-top: 0.3rem;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.metric-icon { font-size: 1.8rem; margin-bottom: 0.4rem; }

/* ── Section header ── */
.section-header {
    font-size: 1.2rem;
    font-weight: 600;
    color: #fff;
    border-left: 4px solid #ef4444;
    padding-left: 12px;
    margin: 1.5rem 0 1rem;
    animation: slideInLeft 0.5s ease;
}

/* ── Streamlit inputs ── */
.stTextInput input, .stNumberInput input {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
    color: #fff !important;
    border-radius: 10px !important;
    caret-color: #ef4444 !important;
}
.stTextInput input:focus {
    border-color: #ef4444 !important;
    box-shadow: 0 0 0 2px rgba(239,68,68,0.25) !important;
}
label, .stSelectbox label, .stTextInput label {
    color: rgba(255,255,255,0.75) !important;
    font-weight: 500 !important;
}

/* ── Primary button ── */
.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(135deg, #dc2626, #ef4444) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.6rem 2rem !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    transition: all 0.3s !important;
    box-shadow: 0 4px 15px rgba(220,38,38,0.4) !important;
}
div[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(220,38,38,0.6) !important;
}

/* ── Divider ── */
.red-divider {
    border: none;
    height: 2px;
    background: linear-gradient(90deg, transparent, #ef4444, transparent);
    margin: 1.5rem 0;
}

/* ── Info box ── */
.info-box {
    background: rgba(59,130,246,0.12);
    border: 1px solid rgba(59,130,246,0.3);
    border-radius: 12px;
    padding: 1rem 1.3rem;
    color: rgba(255,255,255,0.85);
    animation: fadeInUp 0.5s ease;
    margin: 0.8rem 0;
}

/* ── Shimmer text ── */
.shimmer-text {
    background: linear-gradient(90deg, #ef4444, #fca5a5, #ef4444);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 2.5s linear infinite;
    font-weight: 700;
}

/* ── Sidebar toggle button visible ── */
[data-testid="stSidebarCollapseButton"],
[data-testid="stSidebarOpenButton"] {
    visibility: visible !important;
    opacity: 1 !important;
    width: 2.5rem !important;
    height: 2.5rem !important;
    background: #ef4444 !important;
    border-radius: 50% !important;
    border: 2px solid #fff !important;
    box-shadow: 0 4px 15px rgba(239,68,68,0.5) !important;
}
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebarOpenButton"] svg {
    display: block !important;
    fill: #fff !important;
    width: 1.2rem !important;
    height: 1.2rem !important;
}
[data-testid="stSidebarCollapseButton"]:hover,
[data-testid="stSidebarOpenButton"]:hover {
    background: #dc2626 !important;
    transform: scale(1.1) !important;
}

/* ── Force sidebar button visible ── */
section[data-testid="stSidebarContent"] {
    padding-top: 0 !important;
}

/* ── Hide keyboard_double ── */
[data-testid="stSidebarCollapseButton"] span,
[data-testid="stSidebarCollapseButton"] p,
[data-testid="stSidebarCollapseButton"] div {
    display: none !important;
}
[data-testid="stSidebarCollapseButton"]::before {
    content: "❮" !important;
    color: #fff !important;
    font-size: 1rem !important;
}
[data-testid="stSidebarCollapseButton"] {
    visibility: visible !important;
    opacity: 1 !important;
    background: rgba(239,68,68,0.3) !important;
    border-radius: 50% !important;
    border: 1px solid rgba(239,68,68,0.5) !important;
    width: 2rem !important;
    height: 2rem !important;
}

/* ── Hide sidebar collapse button completely ── */
[data-testid="stSidebarCollapseButton"] {
    display: none !important;
}

/* ── Beautiful sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a0505 0%, #2d0a0a 40%, #1a0505 100%) !important;
    border-right: 1px solid rgba(239,68,68,0.2) !important;
    box-shadow: 4px 0 20px rgba(0,0,0,0.4) !important;
}
[data-testid="stSidebar"] > div:first-child {
    padding: 0 0.8rem 1rem 0.8rem !important;
}
[data-testid="stSidebar"] .stButton button {
    background: transparent !important;
    color: rgba(255,255,255,0.7) !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.6rem 1rem !important;
    font-size: 0.9rem !important;
    text-align: left !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
    margin: 1px 0 !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(239,68,68,0.18) !important;
    color: #fff !important;
    padding-left: 1.4rem !important;
    border-left: 3px solid #ef4444 !important;
}

/* ── Selectbox & Input background fix ── */
[data-testid="stSelectbox"] > div > div,
[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #fff !important;
}
[data-baseweb="select"] span {
    color: rgba(255,255,255,0.85) !important;
}
[data-baseweb="popover"] ul {
    background: #1e1b3a !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
}
[data-baseweb="popover"] li {
    color: rgba(255,255,255,0.8) !important;
}
[data-baseweb="popover"] li:hover {
    background: rgba(239,68,68,0.2) !important;
    color: #fff !important;
}

/* ── Text input background fix ── */
[data-baseweb="input"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
}
[data-baseweb="input"] input {
    background: transparent !important;
    color: #fff !important;
}
[data-baseweb="input"]:focus-within {
    border-color: #ef4444 !important;
    box-shadow: 0 0 0 2px rgba(239,68,68,0.2) !important;
}

/* ── Number input fix ── */
[data-baseweb="input"] {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
}
[data-baseweb="input"] input {
    background: transparent !important;
    color: #fff !important;
}
[data-testid="stNumberInput"] button {
    background: rgba(255,255,255,0.08) !important;
    border: none !important;
    color: #fff !important;
    border-radius: 6px !important;
}
[data-testid="stNumberInput"] button:hover {
    background: rgba(239,68,68,0.3) !important;
}

/* ── Date input fix ── */
[data-baseweb="datepicker"] input,
[data-testid="stDateInput"] input {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 10px !important;
    color: #fff !important;
}

/* ── Form container fix ── */
[data-testid="stForm"] {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.08) !important;
    border-radius: 14px !important;
    padding: 1.2rem !important;
}
/* ── Login page redesign ── */
@keyframes glowPulse {
    0%,100% { box-shadow: 0 0 30px rgba(220,38,38,0.2), 0 25px 60px rgba(0,0,0,0.5); }
    50%      { box-shadow: 0 0 60px rgba(220,38,38,0.4), 0 25px 60px rgba(0,0,0,0.5); }
}
@keyframes float {
    0%,100% { transform: translateY(0px); }
    50%      { transform: translateY(-8px); }
}
@keyframes borderGlow {
    0%,100% { border-color: rgba(220,38,38,0.25); }
    50%      { border-color: rgba(220,38,38,0.6); }
}

.login-card {
    background: linear-gradient(145deg, rgba(30,10,10,0.95), rgba(20,5,30,0.95));
    backdrop-filter: blur(20px);
    border: 1px solid rgba(220,38,38,0.25);
    border-radius: 28px;
    padding: 3rem 2.5rem 2rem;
    max-width: 460px;
    margin: 3rem auto;
    animation: fadeInDown 0.8s ease, glowPulse 3s ease-in-out infinite, borderGlow 3s ease-in-out infinite;
}
.blood-icon {
    font-size: 4rem;
    text-align: center;
    display: block;
    margin-bottom: 0.8rem;
    animation: float 3s ease-in-out infinite, heartbeat 2s infinite;
    filter: drop-shadow(0 0 12px rgba(239,68,68,0.8));
}
.login-title {
    font-size: 1.9rem;
    font-weight: 700;
    text-align: center;
    background: linear-gradient(135deg, #fff 0%, #fca5a5 50%, #ef4444 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shimmer 3s linear infinite;
    margin-bottom: 0.8rem;
    letter-spacing: 0.02em;
}
.login-badge {
    display: inline-block;
    background: linear-gradient(135deg, rgba(220,38,38,0.3), rgba(239,68,68,0.15));
    border: 1px solid rgba(220,38,38,0.4);
    border-radius: 20px;
    padding: 4px 20px;
    color: #fca5a5;
    font-size: 0.88rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-align: center;
    width: 100%;
    margin-bottom: 0.6rem;
}
.login-institute {
    text-align: center;
    color: rgba(255,255,255,0.5);
    font-size: 0.82rem;
    letter-spacing: 0.04em;
    margin-bottom: 1.2rem;
    white-space: nowrap;
}
.login-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(220,38,38,0.5), transparent);
    margin: 0.5rem 0 1.5rem;
}

/* ── Sidebar footer ── */
.sidebar-footer {
    margin-top: auto;
    padding: 0.8rem;
    text-align: center;
    border-top: 1px solid rgba(220,38,38,0.2);
}
.sidebar-footer-name {
    color: #fca5a5;
    font-size: 0.82rem;
    font-weight: 600;
    margin-bottom: 2px;
}
.sidebar-footer-dept {
    color: rgba(255,255,255,0.3);
    font-size: 0.72rem;
}
</style>
"""