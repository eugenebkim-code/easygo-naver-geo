import os
import requests
from fastapi import FastAPI, Query

app = FastAPI()

NAVER_KEY_ID = os.getenv("q6kpon71je")
NAVER_KEY = os.getenv("CPthxgTGK896mQXbsn6uU485bDoD3AwN64Z4OQ6z")

NAVER_URL = "https://naveropenapi.apigw.ntruss.com/map-geocode/v2/geocode"


@app.get("/geocode")
def geocode(q: str = Query(..., description="Korean address")):
    headers = {
        "X-NCP-APIGW-API-KEY-ID": NAVER_KEY_ID,
        "X-NCP-APIGW-API-KEY": NAVER_KEY,
    }

    params = {"query": q}

    r = requests.get(
        NAVER_URL,
        headers=headers,
        params=params,
        timeout=10,
    )

    return {
        "status_code": r.status_code,
        "naver_response": r.json(),
    }
