import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="AI Weather App",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ AI Weather Assistant")

st.write(
    "Enter a city name to check its current weather "
    "and get an AI explanation."
)

# API Configuration
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

MODEL = "openai/gpt-oss-20b"


# Function to fetch weather
def get_weather(city):

    if not WEATHER_API_KEY:
        raise ValueError("WEATHER_API_KEY not found in .env")

    response = requests.get(
        WEATHER_URL,
        params={
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": "metric"
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()


# Function to call Groq
def ask_groq(prompt):

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in .env")

    response = requests.post(
        GROQ_URL,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.5
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


# User input
city = st.text_input(
    "Enter City Name",
    placeholder="Example: Kolhapur"
)

if st.button("Get Weather"):

    if not city.strip():

        st.warning("Please enter a city name.")

    else:

        try:

            with st.spinner("Fetching weather information..."):

                weather = get_weather(city.strip())

            # Extract weather details
            city_name = weather["name"]

            temperature = weather["main"]["temp"]

            feels_like = weather["main"]["feels_like"]

            humidity = weather["main"]["humidity"]

            pressure = weather["main"]["pressure"]

            wind_speed = weather["wind"]["speed"]

            condition = weather["weather"][0]["description"]

            # Display weather
            st.success(f"Weather found for {city_name}")

            st.subheader("Current Weather")

            col1, col2, col3 = st.columns(3)

            col1.metric("Temperature", f"{temperature} °C")

            col2.metric("Feels Like", f"{feels_like} °C")

            col3.metric("Humidity", f"{humidity}%")

            st.write("**Condition:**", condition)

            st.write("**Wind Speed:**", f"{wind_speed} m/s")

            st.write("**Pressure:**", f"{pressure} hPa")

            # Prepare LLM prompt
            prompt = f"""
You are a weather assistant.

Explain the following current weather information
in simple English.

City: {city_name}
Temperature: {temperature} Celsius
Feels Like: {feels_like} Celsius
Humidity: {humidity} percent
Weather Condition: {condition}
Wind Speed: {wind_speed} m/s
Pressure: {pressure} hPa

Explain:
1. How the weather feels.
2. Whether it is hot, cold or pleasant.
3. What precautions people should take.
4. Give a simple recommendation.

Use easy English.
Do not invent weather measurements.
"""

            with st.spinner("AI is explaining the weather..."):

                explanation = ask_groq(prompt)

            st.subheader("🤖 AI Weather Explanation")

            st.write(explanation)

        except requests.exceptions.HTTPError as e:

            st.error(f"Weather API Error: {e}")

        except requests.exceptions.ConnectionError:

            st.error("Unable to connect to the Weather API.")

        except Exception as e:

            st.error(f"Error: {str(e)}")