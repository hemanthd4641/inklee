import requests

API_URL = "http://127.0.0.1:8000/api/plan/"

def test_plan_trip(text):
    resp = requests.post(API_URL, json={"text": text})
    print(f"Input: {text}")
    print(f"Status: {resp.status_code}")
    print("Response:", resp.json())
    print("-"*40)

if __name__ == "__main__":
    test_plan_trip("I’m going to go to Bangalore, let’s plan my trip.")
    test_plan_trip("What’s the temperature in Bangalore?")
    test_plan_trip("I’m going to Bangalore, what is the temperature and what places can I visit?")
    test_plan_trip("I’m going to Atlantis, what is the temperature?")
