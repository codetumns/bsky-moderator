import requests
import getpass

# log in (identical to every other script)
password = getpass.getpass("App password: ")
resp = requests.post(
    "https://northsky.social/xrpc/com.atproto.server.createSession",
    json={"identifier": "saturdayafternoondreamcasters.com", "password": password},
)
session = resp.json()
token = session["accessJwt"]
headers = {"Authorization": "Bearer " + token}

# 1. delete the test listitem (you on your own list)
r1 = requests.post(
    "https://northsky.social/xrpc/com.atproto.repo.deleteRecord",
    headers=headers,
    json={"repo": session["did"], "collection": "app.bsky.graph.listitem", "rkey": "3n3ipbqlv7s25"},
)
print("deleted test item:", r1.status_code)

# 2. delete duplicate list #1
r2 = requests.post(
    "https://northsky.social/xrpc/com.atproto.repo.deleteRecord",
    headers=headers,
    json={"repo": session["did"], "collection": "app.bsky.graph.list", "rkey": "3n3iogkynrf2x"},
)
print("deleted dup list 1:", r2.status_code)

# 3. delete duplicate list #2
r3 = requests.post(
    "https://northsky.social/xrpc/com.atproto.repo.deleteRecord",
    headers=headers,
    json={"repo": session["did"], "collection": "app.bsky.graph.list", "rkey": "3n3iov6p4jw2x"},
)
print("deleted dup list 2:", r3.status_code)

