# Stronger Mind (Men's Mental Health)

A minimal, private-by-default Flask app to track mood, journal, practice grounding and breathing, and view simple insights.

## Features
- Mood check-ins (1-10) with optional notes
- Journal entries
- Box breathing visual guide and grounding prompt
- Insights page with a mood trend chart
- Resource links and crisis notice

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export FLASK_APP=app.py
flask run --host 0.0.0.0 --port 5000
```

## Configuration
- `SECRET_KEY`: set for production
- `DATABASE_URL`: default is local SQLite file `app.db`

## Safety and Support
- This app is not medical advice or a substitute for professional care.
- If you are in crisis or considering self-harm, contact local emergency services immediately or visit international helplines: https://www.opencounseling.com/suicide-hotlines

## License
MIT
