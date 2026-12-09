import requests
import getpass
import websocket
import json
from datetime import datetime, timezone

DRY_RUN = False

password = getpass.getpass("App password: ")
resp = requests.post(
	"https://northsky.social/xrpc/com.atproto.server.createSession",
	json={"identifier": "saturdayafternoondreamcasters.com", "password":
password}
)
session = resp.json()
token = session["accessJwt"]
headers = {"Authorization": "Bearer " + token}
LIST_URI = "at://did:plc:6w7smpl2dflibjtsz4gidde3/app.bsky.graph.list/3n3ikvwvovo2x"

seen = set()

def block(did):
	if did in seen:
		return
	seen.add(did)

	if DRY_RUN:
		print("would block:", did)
		return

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
		json={"repo": session["did"], "collection": "app.bsky.graph.listitem", "record": record},
	)
	print(r.status_code, "blocked:", did),

def on_message(ws, message):
	data = json.loads(message)
	if data.get("kind") != "commit":
		return
	commit = data["commit"]
	record = commit.get("record", {})
	desc = record.get("description")
	if desc and "altstream" in desc.lower():
		block(data["did"])

ws = websocket.WebSocketApp(
	"wss://jetstream2.us-east.bsky.network/subscribe?wantedCollections=app.bsky.actor.profile",
	on_message=on_message,
)
print("listening... CTRL+C to stop")
ws.run_forever()
