import streamlit as st
from dotenv import load_dotenv
from utils.styles import load_css

# Load environment configurations
load_dotenv()

# Set page config
st.set_page_config(
    page_title="TaskFlow Pro - Smart To-Do List",
    page_icon="assets/logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session States
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "user" not in st.session_state:
    st.session_state["user"] = None
if "theme" not in st.session_state:
    st.session_state["theme"] = "light"

# Inject custom styles based on the theme in session state
load_css()

# Callback for logout
def logout_action():
    st.session_state["logged_in"] = False
    st.session_state["user"] = None
    st.success("Logged out successfully!")
    st.rerun()

# Define Navigation Pages
login_page = st.Page("pages/Login.py", title="Login", icon="🔑", default=True)
register_page = st.Page("pages/Register.py", title="Register", icon="📝")

dashboard_page = st.Page("pages/Dashboard.py", title="Dashboard", icon="📊", default=True)
history_page = st.Page("pages/History.py", title="History", icon="📜")
profile_page = st.Page("pages/Profile.py", title="Profile", icon="👤")
logout_page = st.Page(logout_action, title="Logout", icon="🚪")

# Display a global Theme Toggle in the Sidebar
with st.sidebar:
    st.markdown("### Navigation Settings")
    theme_opt = st.selectbox(
        "Visual Mode",
        ["Light Mode", "Dark Mode"],
        index=0 if st.session_state["theme"] == "light" else 1,
        key="global_theme_selector"
    )
    new_theme = "light" if theme_opt == "Light Mode" else "dark"
    if new_theme != st.session_state["theme"]:
        st.session_state["theme"] = new_theme
        st.rerun()
    st.write("---")

# Dynamic page rendering based on login status
if not st.session_state["logged_in"]:
    pg = st.navigation({
        "Authentication": [login_page, register_page]
    }, position="sidebar")
else:
    pg = st.navigation({
        "Main Workspace": [dashboard_page, history_page, profile_page],
        "Session Control": [logout_page]
    }, position="sidebar")

# Run the selected page router
pg.run()
