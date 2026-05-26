import streamlit as st
import pandas as pd

from bson.objectid import ObjectId

from database.mongodb import jobs_collection


def applications_page():

    st.title("Applications")

    # FETCH JOBS
    jobs = list(jobs_collection.find({

        "user_email": st.session_state.user_email

    }))

    # NO DATA
    if not jobs:

        st.warning("No Applications Found")

        return

    # CONVERT OBJECT ID
    for job in jobs:

        job["_id"] = str(job["_id"])

    # SEARCH
    search = st.text_input("Search Company")

    # FILTER
    status_filter = st.selectbox(

        "Filter Status",

        [
            "All",
            "Applied",
            "Interview",
            "Offer",
            "Rejected"
        ]

    )

    # FILTERED JOBS
    filtered_jobs = []

    for job in jobs:

        matches_search = (
            search.lower() in job["company"].lower()
        )

        matches_status = (

            status_filter == "All"

            or

            job["status"] == status_filter
        )

        if matches_search and matches_status:

            filtered_jobs.append(job)

    # DATAFRAME
    df = pd.DataFrame(filtered_jobs)

    st.dataframe(df)

    # -----------------------------------
    # DELETE SECTION
    # -----------------------------------

    st.divider()

    st.subheader("Delete Application")

    if filtered_jobs:

        job_ids = {

            f"{job['company']} - {job['role']}": job["_id"]

            for job in filtered_jobs
        }

        selected_job = st.selectbox(

            "Select Job to Delete",

            list(job_ids.keys())

        )

        if st.button("Delete Application"):

            jobs_collection.delete_one({

                "_id": ObjectId(job_ids[selected_job])

            })

            st.success("Application Deleted")

            st.rerun()

    # -----------------------------------
    # EDIT SECTION
    # -----------------------------------

    st.divider()

    st.subheader("Edit Application")

    if filtered_jobs:

        selected_edit = st.selectbox(

            "Select Job to Edit",

            list(job_ids.keys()),

            key="edit"

        )

        job_id = job_ids[selected_edit]

        job_data = jobs_collection.find_one({

            "_id": ObjectId(job_id)

        })

        new_role = st.text_input(

            "Update Role",

            value=job_data["role"]

        )

        new_status = st.selectbox(

            "Update Status",

            [

                "Applied",
                "Interview",
                "Offer",
                "Rejected"

            ],

            index=[

                "Applied",
                "Interview",
                "Offer",
                "Rejected"

            ].index(job_data["status"])

        )

        new_notes = st.text_area(

            "Update Notes",

            value=job_data.get("notes", "")

        )

        if st.button("Update Application"):

            jobs_collection.update_one(

                {

                    "_id": ObjectId(job_id)

                },

                {

                    "$set": {

                        "role": new_role,
                        "status": new_status,
                        "notes": new_notes

                    }

                }

            )

            st.success("Application Updated")

            st.rerun()

    # -----------------------------------
    # RESUME DOWNLOAD SECTION
    # -----------------------------------

    st.divider()

    st.subheader("Uploaded Resumes")

    for job in filtered_jobs:

        if job.get("resume_path"):

            st.write(

                f"{job['company']} Resume"

            )

            with open(job["resume_path"], "rb") as file:

                st.download_button(

                    label="Download Resume",

                    data=file,

                    file_name=job["resume_path"].split("/")[-1]

                )