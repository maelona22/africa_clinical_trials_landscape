import requests

BASE_URL = "https://clinicaltrials.gov/api/v2/studies"

all_studies = []   # an empty list that we'll fill up, page by page
params = {
    "query.locn": "Nigeria",
    "pageSize": 100,
}

while True:
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()  # stop with a clear error if the request failed
    data = response.json()       # turn the JSON text into Python dictionaries and lists


    # 1. Add this page's studies to all_studies
    all_studies.extend(data["studies"])

    # 2. Get the bookmark (.get returns None instead of crashing if it's missing)
    token = data.get("nextPageToken")

    # 3. No bookmark means this was the last page, so stop the loop
    if token is None:
        break

    # 4. Otherwise, put the bookmark in the order slip for the next request
    params["pageToken"] = token

print("Downloaded:", len(all_studies))