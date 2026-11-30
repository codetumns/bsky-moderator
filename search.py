import requests

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.searchActors?q=altstream&limit=25"
data = requests.get(url).json()
matches = []

for actor in data["actors"]:
	bio = actor["description"]
	did = actor["did"]

	if "altstream" in bio.lower():
		matches.append(actor["did"])



print(f"{matches}")
total = len(matches)
print(f"Found {total} accounts")
