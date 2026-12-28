"""API client pattern: build request, parse JSON, handle errors (offline demo)."""
import json
def fake_api(city):
    data={"Tehran":{"temp":31,"sky":"sunny"},"Shiraz":{"temp":35,"sky":"clear"}}
    if city not in data: raise KeyError(f"unknown city {city}")
    return json.dumps({"city":city,**data[city]})
for city in ["Tehran","Shiraz","Nowhere"]:
    try: print(json.loads(fake_api(city)))
    except KeyError as e: print("error:",e)
