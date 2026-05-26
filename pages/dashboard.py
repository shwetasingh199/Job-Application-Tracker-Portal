import streamlit as st
from database.mongodb import jobs_collection

def dashboard_page():

    st.title("Dashboard")

    jobs = list(jobs_collection.find({
        "user_email": st.session_state.user_email
    }))

    total = len(jobs)

    applied = len([
        j for j in jobs if j["status"] == "Applied"
    ])

    interview = len([
        j for j in jobs if j["status"] == "Interview"
    ])

    offer = len([
        j for j in jobs if j["status"] == "Offer"
    ])

    rejected = len([
        j for j in jobs if j["status"] == "Rejected"
    ])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Applications", total)
    col2.metric("Interviews", interview)
    col3.metric("Offers", offer)
    col4.metric("Rejected", rejected)

    st.divider()

    st.subheader("Recent Applications")

    recent_jobs = jobs[-5:]

    for job in recent_jobs:

        st.container(border=True)

        st.write(f"### {job['company']}")
        st.write(f"Role: {job['role']}")
        st.write(f"Status: {job['status']}")