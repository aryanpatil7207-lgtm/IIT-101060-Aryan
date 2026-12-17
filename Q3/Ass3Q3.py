
import streamlit as st
import pandas as pd
import hashlib
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

USERS_FILE = os.path.join(BASE_DIR, "users.csv")
HISTORY_FILE = os.path.join(BASE_DIR, "userfiles.csv")

if not os.path.exists(USERS_FILE):
    pd.DataFrame(
        columns=["userid", "password"]
    ).to_csv(USERS_FILE, index=False)

if not os.path.exists(HISTORY_FILE):
    pd.DataFrame(
        columns=["userid", "csv_filename", "datetime"]
    ).to_csv(HISTORY_FILE, index=False)


# Password hashing function
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "userid" not in st.session_state:
    st.session_state.userid = ""


st.set_page_config(page_title="CSV Explorer", page_icon="📊")

st.title("CSV Explorer Application")

if not st.session_state.logged_in:

    menu = st.sidebar.radio(
        "Menu",
        ["Home", "Login", "Register"]
    )
else:

    st.sidebar.success(
        f"Welcome, {st.session_state.userid}"
    )

    menu = st.sidebar.radio(
        "Menu",
        ["Explore CSV", "See History", "Logout"]
    )

if menu == "Home":

    st.header("Welcome to CSV Explorer")

    st.write(
        "Register or Login to explore CSV files "
        "and maintain your upload history."
    )

elif menu == "Register":

    st.header("User Registration")

    with st.form("register_form"):

        new_user = st.text_input("Enter User ID")
        new_password = st.text_input(
            "Enter Password",
            type="password"
        )
        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        register = st.form_submit_button("Register")

    if register:

        if not new_user.strip() or not new_password:
            st.warning("Please fill all fields.")

        elif new_password != confirm_password:
            st.error("Passwords do not match.")

        else:

            users = pd.read_csv(USERS_FILE)

            if new_user.strip().lower() in users["userid"].astype(str).str.lower().values:
                st.error("User ID already exists.")

            else:

                new_data = pd.DataFrame([{
                    "userid": new_user.strip().lower(),
                    "password": hash_password(new_password)
                }])
                users = pd.concat(
                    [users, new_data],
                    ignore_index=True
                )

                users.to_csv(USERS_FILE, index=False)

                st.success("Registration successful! Please Login.")

elif menu == "Login":

    st.header("User Login")

    with st.form("login_form"):

        username = st.text_input("Enter User ID")
        password = st.text_input(
            "Enter Password",
            type="password"
        )

        login = st.form_submit_button("Login")

    if login:

        users = pd.read_csv(USERS_FILE)

        username = username.strip().lower()

        user = users[
            users["userid"].astype(str).str.lower() == username
        ]

        if not user.empty:

            stored_password = user.iloc[0]["password"]

            if stored_password == hash_password(password):

                st.session_state.logged_in = True
                st.session_state.userid = username

                st.success("Login Successful!")
                st.rerun()

            else:
                st.error("Invalid Password.")

        else:
            st.error("User ID not found. Please Register.")

elif menu == "Explore CSV":

    st.header("Explore CSV File")

    uploaded_file = st.file_uploader(
        "Upload CSV File",
        type=["csv"]
    )

    if st.button("Load CSV"):

        if uploaded_file is not None:

            try:

                df = pd.read_csv(uploaded_file)

                st.success("CSV uploaded successfully!")

                st.subheader("CSV Data")
                st.dataframe(df)

                # Save upload history
                history = pd.read_csv(HISTORY_FILE)

                new_history = pd.DataFrame([{
                    "userid": st.session_state.userid,
                    "csv_filename": uploaded_file.name,
                    "datetime": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )
                }])

                history = pd.concat(
                    [history, new_history],
                    ignore_index=True
                )

                history.to_csv(HISTORY_FILE, index=False)

                st.success("Upload history saved!")

            except Exception as err:
                st.error(f"Error reading CSV: {err}")

        else:
            st.warning("Please upload a CSV file first.")

elif menu == "See History":

    st.header("CSV Upload History")

    history = pd.read_csv(HISTORY_FILE)

    user_history = history[
        history["userid"] == st.session_state.userid
    ]
    if not user_history.empty:
        st.dataframe(
            user_history,
            use_container_width=True
        )
        st.info(
            f"Total uploads: {len(user_history)}"
        )
    else:
        st.info("You have not uploaded any CSV files yet.")

elif menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.userid = ""

    st.success("Thank you for using CSV Explorer!")

    st.rerun()
