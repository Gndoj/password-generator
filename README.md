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
## View

<img width="952" height="416" alt="image" src="https://github.com/user-attachments/assets/0fa9173c-e421-447d-a3e0-85b83f02a80f" />
