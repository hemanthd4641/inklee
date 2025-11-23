# Tourism Planner

A multi-agent tourism planning system using Django, Google Gemini LLM, and real-world APIs for weather and places.

## Features
- Natural language trip planning
- Real-time weather and tourist places via APIs
- Friendly summaries via Gemini LLM

## Setup
1. Clone the repo
2. Create a virtual environment
3. Install requirements: `pip install -r requirements.txt`
4. Set your Gemini API key in `.env`
5. Run migrations: `python manage.py migrate`
6. Start server: `python manage.py runserver`

## API
- POST `/api/plan/` with `{ "text": "<user message>" }`

## Frontend
- Open `frontend/index.html` in your browser
