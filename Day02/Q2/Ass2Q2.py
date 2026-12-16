import requests 
import json 
from dotenv import load_dotenv
import os

load_dotenv()

try:
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    weather_api_key =os.getenv("weather_api_key")
    city = input("Enter the City name: ")
    params ={
        "q": city,
        "appid": weather_api_key,
        "units": "metric"
    }
    response = requests.get(weather_url,params=params)
    response.raise_for_status()
    result =response.json()
    print(json.dumps(result,indent=2))

except Exception as err:
    print("ERROR",err)