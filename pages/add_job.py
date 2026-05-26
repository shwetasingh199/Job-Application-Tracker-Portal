import streamlit as st
import os

from database.mongodb import jobs_collection

def add_job_page():

    st.title("Add Job Application")

    # COMPANY INPUT
    company = st.text_input("Company Name")

    # ROLE INPUT
    role = st.text_input("Role")

    # STATUS DROPDOWN
    status = st.selectbox(

        "Status",

        [
            "Applied",
            "Interview",
            "Offer",
            "Rejected"
        ]
    )

    # NOTES
    notes = st.text_area("Notes")

    # FILE UPLOADER
    resume = st.file_uploader(

        "Upload Resume",

        type=["pdf", "docx"]

    )

    # BUTTON
    if st.button("Add Application"):

        # DEFAULT EMPTY PATH
        resume_path = ""

        # CREATE uploads FOLDER IF NOT EXISTS
        os.makedirs("uploads", exist_ok=True)

        # SAVE FILE
        if resume:

            resume_path = f"uploads/{resume.name}"

            with open(resume_path, "wb") as f:

                f.write(resume.getbuffer())

        # INSERT INTO MONGODB
        jobs_collection.insert_one({

            "company": company,
            "role": role,
            "status": status,
            "notes": notes,
            "resume_path": resume_path,
            "user_email": st.session_state.user_email

        })

        st.success("Application Added Successfully")