import streamlit as st
import bcrypt

from database.mongodb import users_collection

def register_user():

    st.subheader("Register")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        existing_user = users_collection.find_one({
            "email": email
        })

        if existing_user:
            st.error("User already exists")

        else:

            hashed_password = bcrypt.hashpw(
                password.encode('utf-8'),
                bcrypt.gensalt()
            )

            users_collection.insert_one({
                "name": name,
                "email": email,
                "password": hashed_password
            })

            st.success("Registration Successful")
            