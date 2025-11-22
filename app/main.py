from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_URL = "https://www.alphavantage.co/query?function=ALL_COMMODITIES&interval=monthly&apikey=demo"


@app.get("/commodities")
async def commodities():
    async with httpx.AsyncClient(timeout=10.0) as client:
        r = await client.get(API_URL)

    if r.status_code != 200:
        raise HTTPException(status_code=502, detail="Upstream error")

    raw = r.json()
    data = raw.get("data", [])

    cleaned = []
    for item in data:
        date = item.get("date")
        value = item.get("value")

        if value in ".":
            continue

        try:
            float_value = float(value)
            datetime.fromisoformat(date)
        except Exception:
            continue

        cleaned.append({"date": date, "value": float_value})

    cleaned.sort(key=lambda x: x["date"])
    cleaned = cleaned[-18:-6:1]

    return {
        "name": raw.get("name"),
        "interval": raw.get("interval"),
        "unit": raw.get("unit"),
        "data": cleaned,
    }
