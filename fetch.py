import requests

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=jay.bsky.team"
r = requests.get(url)

print(type(r.text))
print(type(r.json()))
