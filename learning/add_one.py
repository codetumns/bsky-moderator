import requests
import getpass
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

record = {
    "$type": "app.bsky.graph.listitem",
    "subject": "did:plc:6w7smpl2dflibjtsz4gidde3",   # test: your own DID
    "list": LIST_URI,
    "createdAt": now,
}

resp2 = requests.post(
    "https://northsky.social/xrpc/com.atproto.repo.createRecord",
    headers=headers,
    json={
        "repo": session["did"],
        "collection": "app.bsky.graph.listitem",
        "record": record,
    },
)

print(resp2.status_code)
print(resp2.json())

