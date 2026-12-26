# Password Generator

## Nisja lokale (Python 3.12)
    python -m venv .venv
    .venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt
    python app.py                 # http://127.0.0.1:5000
    pytest

## Publikimi në Render
Ngarko kodin në GitHub, pastaj krijo një "Web Service":
- Build Command: `pip install -r requirements.txt`
- Start Command: `gunicorn app:app`
