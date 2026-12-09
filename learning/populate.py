import requests
import getpass
import time
from datetime import datetime, timezone

password = getpass.getpass("App password: ")
resp = requests.post(
    "https://northsky.social/xrpc/com.atproto.server.createSession",
    json={"identifier": "saturdayafternoondreamcasters.com", "password": password},
)
session = resp.json()
token = session["accessJwt"]
headers = {"Authorization": "Bearer " + token}

LIST_URI = "at://did:plc:6w7smpl2dflibjtsz4gidde3/app.bsky.graph.list/3n3ikvwvovo2x"

now = datetime.now(timezone.utc).isoformat()

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.searchActors?q=altstream&&limit=25"
data = requests.get(url).json()
matches = []

for actor in data["actors"]:
	bio = actor["description"]
	did = actor["did"]

	if "altstream" in bio.lower():
		matches.append(actor["did"])

for did in matches:
	now = datetime.now(timezone.utc).isoformat()
	record = {
		"$type": "app.bsky.graph.listitem",
		"subject": did, 
		"list": LIST_URI,
		"createdAt": now,
	}
	r = requests.post(
		"https://northsky.social/xrpc/com.atproto.repo.createRecord",
		headers=headers,
		json={
			"repo": session["did"],
			"collection": "app.bsky.graph.listitem",
			"record": record,
		},
	)
	print(r.status_code, did)
	time.sleep(1)


