import requests

API_KEY_ID = "o44hb1g8x6"
API_KEY = "j60Ic18UnGFEqGsMfRDrIbPnt6cQqh1WMN5TJAwG"

url = "https://naveropenapi.apigw.ntruss.com/map-geocode/v2/geocode"

params = {
    "query": "충남 아산시 둔포면 중앙공원로 51"
}

headers = {
    "X-NCP-APIGW-API-KEY-ID": API_KEY_ID,
    "X-NCP-APIGW-API-KEY": API_KEY,
}

print("Sending request to Naver Geocoding...")

r = requests.get(url, params=params, headers=headers, timeout=10)

print("STATUS CODE:", r.status_code)
print("RESPONSE:")
print(r.text)