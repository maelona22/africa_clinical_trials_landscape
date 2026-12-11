import requests

BASE_URL = "https://clinicaltrials.gov/api/v2/studies"

# The "order slip": what we're asking the API for
params = {
    "query.locn": "Nigeria",
    "pageSize": 5,
    "countTotal": "true",
}

response = requests.get(BASE_URL, params=params, timeout=30)
response.raise_for_status()  # stop with a clear error if the request failed
data = response.json()       # turn the JSON text into Python dictionaries and lists

print("Total trials:", data["totalCount"])
print("Keys in the response:", list(data.keys()))
print()

count = 1
for i, study in enumerate(data["studies"], start=1):
    print(f"{i}. {study['protocolSection']['identificationModule']['briefTitle']}")
