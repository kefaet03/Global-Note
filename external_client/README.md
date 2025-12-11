# External Notes Viewer

This minimal Flask app demonstrates how an external program can call the public read-only API of the Simple Note Manager.

Run (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5001 to see the notes fetched from the main app at `http://localhost:5000/public/api/notes`.
