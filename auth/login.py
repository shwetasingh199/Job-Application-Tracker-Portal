import streamlit as st
import bcrypt

from database.mongodb import users_collection

def login_user():

    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        user = users_collection.find_one({
            "email": email
        })

        if user:

            if bcrypt.checkpw(
                password.encode('utf-8'),
                user["password"]
            ):

                st.session_state.logged_in = True
                st.session_state.user_email = email

                st.success("Login Successful")

            else:
                st.error("Wrong Password")

        else:
            st.error("User Not Found")