import requests
import getpass
from datetime import datetime, timezone

password = getpass.getpass("App password: ")
resp = requests.post(
	"https://northsky.social/xrpc/com.atproto.server.createSession",
	json={"identifier": "saturdayafternoondreamcasters.com", "password":
password},
)
session = resp.json()
token = session["accessJwt"]

headers = {"Authorization": "Bearer " + token}

now = datetime.now(timezone.utc).isoformat()

record = {
	"$type": "app.bsky.graph.list",
	"name": "Altstream in bio",
	"purpose": "app.bsky.graph.defs#modlist",
	"description": "Accounts whose bio mentions altstream",
	"createdAt": now,
}

resp2 = requests.post(
	"https://northsky.social/xrpc/com.atproto.repo.createREcord",
	headers=headers,
	json={
		"repo": session["did"],
		"collection": "app.bsky.graph.list",
		"record": record, 
	},
)

print(resp2.status_code)
print(resp2.json())
