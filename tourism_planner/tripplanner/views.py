from django.http import HttpResponse
import os
# Serve the frontend index.html at the root URL
def frontend(request):
	frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend', 'index.html')
	try:
		with open(frontend_path, encoding='utf-8') as f:
			return HttpResponse(f.read(), content_type='text/html')
	except Exception:
		return HttpResponse('<h1>Frontend not found</h1>', status=404)

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json
from .gemini import gemini_intent_and_place, gemini_friendly_summary
from .geocoding import get_coordinates, GeocodingError
from .weather import get_weather, WeatherError
from .places import get_places, PlacesError

@csrf_exempt
def plan_trip(request):
	if request.method != 'POST':
		return JsonResponse({'error': 'Only POST allowed.'}, status=405)
	try:
		data = json.loads(request.body)
		user_text = data.get('text', '')
	except Exception:
		return JsonResponse({'error': 'Invalid JSON.'}, status=400)

	# Step 1: Use Gemini to extract place and intent
	gemini_result = gemini_intent_and_place(user_text)
	place = gemini_result.get('place')
	intent = gemini_result.get('intent')
	if not place:
		summary = gemini_friendly_summary(user_text, error="I don’t know this place exists.")
		return JsonResponse({'error': "I don’t know this place exists.", 'summary': summary}, status=404)

	# Step 2: Geocode
	try:
		coords = get_coordinates(place)
		if not coords:
			summary = gemini_friendly_summary(user_text, error="I don’t know this place exists.")
			return JsonResponse({'error': "I don’t know this place exists.", 'summary': summary}, status=404)
		lat, lon = coords
	except GeocodingError:
		summary = gemini_friendly_summary(user_text, error="Geocoding service unavailable.")
		return JsonResponse({'error': "Geocoding service unavailable.", 'summary': summary}, status=503)

	weather = None
	places = None
	errors = []

	# Step 3: Weather
	if intent in ["weather", "both", "full trip planning"]:
		try:
			weather = get_weather(lat, lon)
		except WeatherError:
			errors.append("Weather service unavailable right now.")

	# Step 4: Places
	if intent in ["places", "both", "full trip planning"]:
		try:
			places = get_places(lat, lon)
		except PlacesError:
			errors.append("Places service unavailable.")

	error = errors[0] if errors else None
	summary = gemini_friendly_summary(user_text, weather=weather, places=places, error=error)
	return JsonResponse({
		'place': place,
		'intent': intent,
		'weather': weather,
		'places': places,
		'error': error,
		'summary': summary
	})
