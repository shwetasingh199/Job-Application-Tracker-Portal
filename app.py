import streamlit as st

# AUTH PAGES
from auth.login import login_user
from auth.register import register_user

# MAIN PAGES
from pages.dashboard import dashboard_page
from pages.add_job import add_job_page
from pages.applications import applications_page
from pages.analytics import analytics_page
from pages.kanban import kanban_page


# -----------------------------------
# PAGE CONFIG
# -----------------------------------

st.set_page_config(
    page_title="Job Application Tracker",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------------
# LOAD CUSTOM CSS
# -----------------------------------

def load_css():

    with open("assets/styles.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()


# -----------------------------------
# SESSION STATE
# -----------------------------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_email" not in st.session_state:
    st.session_state.user_email = ""


# -----------------------------------
# APP TITLE
# -----------------------------------

st.title("💼 Job Application Tracker Portal")


# -----------------------------------
# NOT LOGGED IN
# -----------------------------------

if not st.session_state.logged_in:

    menu = st.sidebar.selectbox(

        "Authentication",

        [
            "Login",
            "Register"
        ]

    )

    if menu == "Login":
        login_user()

    elif menu == "Register":
        register_user()


# -----------------------------------
# LOGGED IN
# -----------------------------------

else:

    st.sidebar.success(
        f"Logged in as: {st.session_state.user_email}"
    )

    dashboard_menu = st.sidebar.radio(

        "Navigation",

        [
            "Dashboard",
            "Add Job",
            "Applications",
            "Analytics",
            "Kanban"
        ]

    )

    # DASHBOARD
    if dashboard_menu == "Dashboard":
        dashboard_page()

    # ADD JOB
    elif dashboard_menu == "Add Job":
        add_job_page()

    # APPLICATIONS
    elif dashboard_menu == "Applications":
        applications_page()

    # ANALYTICS
    elif dashboard_menu == "Analytics":
        analytics_page()

    # KANBAN
    elif dashboard_menu == "Kanban":
        kanban_page()


    # LOGOUT BUTTON
    st.sidebar.divider()

    if st.sidebar.button("Logout"):

        st.session_state.logged_in = False
        st.session_state.user_email = ""

        st.success("Logged Out Successfully")

        st.rerun()