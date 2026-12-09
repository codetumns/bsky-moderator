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

r = requests.get(
    "https://public.api.bsky.app/xrpc/app.bsky.graph.getList",
    params={"list": LIST_URI, "limit": 100},
)
data = r.json()

existing = set()
for item in data.get("items", []):
    existing.add(item["subject"]["did"])

cursor = None
url = "https://public.api.bsky.app/xrpc/app.bsky.actor.searchActors"
candidates = []                       # ← lives BEFORE the loop, not inside

VARIANTS = ["altstream", "alt stream", "alt-stream", "alt.stream", "altstream.online"]

def mentions_altstream(profile):
    fields = [profile.get(k) for k in ("displayName", "description", "pronouns", "website")]
    for link in profile.get("links", []):
        fields += [link.get("url"), link.get("title")]
    text = " ".join(f for f in fields if f).lower()
    return any(v in text for v in VARIANTS)

# ---- DISCOVER: search collects every DID ----
while True:
    params = {"q": "altstream", "limit": 100}
    if cursor is not None:
        params["cursor"] = cursor

    data = requests.get(url, params=params).json()

    actors = data.get("actors", [])
    if not actors:
        break

    for actor in actors:
        candidates.append(actor["did"])

    cursor = data.get("cursor")
    if cursor is None:
        break

# ---- VERIFY: fetch each full profile, keep matches ----
matched = []
for did in candidates:
    p = requests.get(
        "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile",
        params={"actor": did},
    ).json()
    if mentions_altstream(p):
        matched.append(did)

new = [d for d in matched if d not in existing]

for did in new:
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

print("Already listed:", len(existing))
print("Candidates:",     len(candidates))
print("New:",            len(new))



