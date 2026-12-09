import requests

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.searchActors"

cursor = None
matches = []

while True:
    params = {"q": "altstream", "limit": 100}
    if cursor is not None:
        params["cursor"] = cursor

    data = requests.get(url, params=params).json()

    actors = data.get("actors", [])
    if not actors:

        break

    for actor in actors:
	    bio = actor["description"]
	    did = actor["did"]

	    if "altstream" in bio.lower():
		    matches.append(actor["did"])

cursor = data.get("cursor")

    if cursor is None:
        break

print("Total:", len(matches))
