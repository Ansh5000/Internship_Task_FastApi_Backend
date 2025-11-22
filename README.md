# commodities-backend

FastAPI backend for the Commodities Dashboard.

## Run locally
python -m venv venv
# mac / linux
source venv/bin/activate
# windows (PowerShell)
# .\\venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
