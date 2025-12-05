from flask import Flask, render_template, request, url_for, redirect
import streamlit as st
import requests
import json
from datetime import datetime, timedelta
import folium
from streamlit_folium import st_folium

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('input.html')

@app.route("/search", methods = ["POST", "GET"])
def search():
    if request.method == 'POST':
        x = request.form["City"].capitalize()
        with open("in.json","r",encoding="utf-8") as f:
            Data = json.load(f)
        lat = None
        lng = None
        for i in Data:
            if x == i["city"].strip():
                lat = i["lat"]
                lng = i["lng"]
                break
        if lat is None or lng is None:
            return render_template('warning.html', err = x)
        else:
            params = {
                "latitude": lat,
                "longitude": lng,
                "daily": "temperature_2m_min,temperature_2m_max,sunset,sunrise",
                "hourly": "temperature_2m,precipitation_probability,rain,cloud_cover,wind_speed_10m,sunshine_duration,is_day"
                    }
            r = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
            data = r.json()
        GMT_time = datetime.now() - timedelta(hours=5 , minutes=30)
        for i in range(len(data["hourly"]['time'])):
           t = datetime.strptime(data['hourly']['time'][i], "%Y-%m-%dT%H:%M")
           if GMT_time.date() == t.date() and GMT_time.hour==t.hour:
            
            Temperature = data["hourly"]["temperature_2m"][i]
            Precipitation = data["hourly"]["precipitation_probability"][i]
            Rain = data["hourly"]["rain"][i]
            Cloud_Cover = data["hourly"]["cloud_cover"][i]
            Wind_Speed = data["hourly"]["wind_speed_10m"][i]
            Sunshine_Duration = data["hourly"]["sunshine_duration"][i]
            return render_template('output.html', temperature = Temperature, precipitation = Precipitation, rain = Rain, cloud_cover = Cloud_Cover, wind_speed = Wind_Speed, sunshine_duration = Sunshine_Duration)






if __name__ == "__main__":
    app.run(debug = True)
