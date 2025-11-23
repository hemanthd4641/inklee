import os
import requests
from dotenv import load_dotenv


load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
print(f"[Gemini Debug] Loaded GEMINI_API_KEY: {GEMINI_API_KEY}")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent"

class GeminiError(Exception):
    pass

def gemini_intent_and_place(user_text):
    """
    Use Gemini to extract place and intent from user text.
    Returns: dict with keys: place, intent, error (optional)
    """
    prompt = f"""
    Extract the city or place and the user's intent (weather, places, both, or full trip planning) from this text. 
    Respond in JSON: {{\"place\": <place>, \"intent\": <intent>}}. If no place, set place to null. If unclear, set intent to null.
    Text: {user_text}
    """
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    params = {"key": GEMINI_API_KEY}
    try:
        resp = requests.post(GEMINI_API_URL, params=params, json=data, timeout=10)
        print(f"[Gemini Debug] Status: {resp.status_code}, Response: {resp.text}")
        resp.raise_for_status()
        result = resp.json()
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        import json as _json
        return _json.loads(text)
    except Exception as e:
        print(f"[Gemini Debug] Exception: {e}")
        return {"error": str(e)}

def gemini_friendly_summary(user_text, weather=None, places=None, error=None):
    """
    Use Gemini to generate a friendly summary sentence for the user.
    """
    prompt = """
    Given the following user request, weather info, places list, and error, generate a friendly, natural-language response. If error is present, respond with the error only. Otherwise, summarize the weather and/or places as appropriate. Do not hallucinate data.
    User: {user_text}
    Weather: {weather}
    Places: {places}
    Error: {error}
    """
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    params = {"key": GEMINI_API_KEY}
    try:
        resp = requests.post(GEMINI_API_URL, params=params, json=data, timeout=10)
        print(f"[Gemini Debug] Status: {resp.status_code}, Response: {resp.text}")
        resp.raise_for_status()
        result = resp.json()
        text = result["candidates"][0]["content"]["parts"][0]["text"]
        return text.strip()
    except Exception as e:
        print(f"[Gemini Debug] Exception: {e}")
        return "LLM service unavailable."
