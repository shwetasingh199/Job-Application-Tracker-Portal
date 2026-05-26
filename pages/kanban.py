import streamlit as st

from database.mongodb import jobs_collection

def kanban_page():

    st.title("Application Pipeline")

    jobs = list(jobs_collection.find({
        "user_email": st.session_state.user_email
    }))

    statuses = [
        "Applied",
        "Interview",
        "Offer",
        "Rejected"
    ]

    cols = st.columns(len(statuses))

    for idx, status in enumerate(statuses):

        with cols[idx]:

            st.subheader(status)

            filtered = [
                j for j in jobs
                if j["status"] == status
            ]

            for job in filtered:

                with st.container(border=True):

                    st.write(f"### {job['company']}")
                    st.write(job["role"])