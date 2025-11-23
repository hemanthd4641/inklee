import streamlit as st
from tripplanner.gemini import gemini_intent_and_place, gemini_friendly_summary
from tripplanner.geocoding import get_coordinates, GeocodingError
from tripplanner.weather import get_weather, WeatherError
from tripplanner.places import get_places, PlacesError
import os
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(page_title="Tourism Planner", layout="centered")
st.title("Tourism Planner")

user_text = st.text_input("Enter your trip request:", "I’m going to go to Bangalore, let’s plan my trip.")
if st.button("Plan Trip"):
    with st.spinner("Planning your trip..."):
        gemini_result = gemini_intent_and_place(user_text)
        place = gemini_result.get('place')
        intent = gemini_result.get('intent')
        error = None
        weather = None
        places = None
        errors = []
        if not place:
            error = "I don’t know this place exists."
        else:
            try:
                coords = get_coordinates(place)
            except GeocodingError:
                error = "Geocoding service unavailable."
                coords = None
            if not coords:
                error = "I don’t know this place exists."
            else:
                lat, lon = coords
                if intent in ["weather", "both", "full trip planning"]:
                    try:
                        weather = get_weather(lat, lon)
                    except WeatherError:
                        errors.append("Weather service unavailable right now.")
                if intent in ["places", "both", "full trip planning"]:
                    try:
                        places = get_places(lat, lon)
                    except PlacesError:
                        errors.append("Places service unavailable.")
                if errors:
                    error = errors[0]
        summary = gemini_friendly_summary(user_text, weather=weather, places=places, error=error)
        st.markdown(f"**Summary:** {summary}")
        if weather:
            st.markdown(f"**Weather:** {weather['temperature']}°C, Rain chance: {weather['precipitation_probability']}%")
        if places:
            st.markdown("**Places to visit:**")
            st.write(places)
        if error:
            st.error(error)
