import streamlit as st
import pandas as pd
import plotly.express as px

from database.mongodb import jobs_collection

def analytics_page():

    st.title("Analytics Dashboard")

    jobs = list(jobs_collection.find({
        "user_email": st.session_state.user_email
    }))

    if not jobs:
        st.warning("No Data")
        return

    df = pd.DataFrame(jobs)

    pie_chart = px.pie(
        df,
        names="status",
        title="Status Distribution"
    )

    st.plotly_chart(pie_chart)

    bar_chart = px.bar(
        df,
        x="company",
        color="status",
        title="Applications by Company"
    )

    st.plotly_chart(bar_chart)

    status_counts = df["status"].value_counts()

    st.subheader("Statistics")

    st.write(status_counts)