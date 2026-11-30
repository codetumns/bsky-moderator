import requests
import getpass

handle = "saturdayafternoondreamcasters.com"            # your real handle, e.g. you.bsky.social

password = getpass.getpass("App password: ")

resp = requests.post(
    "https://northsky.social/xrpc/com.atproto.server.createSession",
    json={"identifier": handle, "password": password},
)

session = resp.json()


print(session["did"])
print(session["handle"])
print(session["accessJwt"][:20] + "...")

