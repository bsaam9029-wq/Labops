# LabOps – Laboratory Management with Autonomous Agents (free AI via Groq)

Get a free key: https://console.groq.com -> API Keys (no credit card).

Run locally:
    pip install -r requirements.txt
    export GROQ_API_KEY=your_key      # Windows: set GROQ_API_KEY=your_key
    python app.py                     # open http://localhost:5000

Deploy on Render (free): push this folder to GitHub -> New Web Service
Build: pip install -r requirements.txt
Start: gunicorn app:app
Environment variable: GROQ_API_KEY
