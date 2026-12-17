
import streamlit as st
import os
from dotenv import load_dotenv
import requests

load_dotenv()


VALID_USERNAME = "aryan"
VALID_PASSWORD = "Aryan@123"


if "login" not in st.session_state:
    st.session_state.login = False

if "thanks" not in st.session_state:
    st.session_state.thanks = False


if not st.session_state.login:

    st.title("Login Form")

    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):

        if username == VALID_USERNAME and password == VALID_PASSWORD:
            st.session_state.login = True
            st.session_state.thanks = False
            st.rerun()

        else:
            st.error("Invalid Username or Password")

    if st.session_state.thanks:
        st.success("Thank you for using our application!")

else:

    st.title("Welcome to My Weather Application")

    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):

        WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

        weather_params = {
            "q": city,
            "appid": os.getenv("weather_api_key"),
            "units": "metric"
        }

        try:
            if not city:
                st.warning("Please enter a city name.")

            else:
                resp = requests.get(
                    WEATHER_URL,
                    params=weather_params,
                    timeout=10
                )

                resp.raise_for_status()

                result = resp.json()

                st.success("Weather data fetched successfully!")

                st.subheader(f"Weather in {city}")
                st.json(result)

        except requests.exceptions.RequestException as err:
            st.error("API ERROR: " + str(err))

    st.divider()

    if st.button("Logout"):
        st.session_state.login = False
        st.session_state.thanks = True
        st.rerun()
