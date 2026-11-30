import requests

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor=jay.bsky.team"
data = requests.get(url).json()

handle = data["handle"]
name = data["displayName"]
bio = data["description"]
followers = data["followersCount"]

print(f"Handle: {handle}")
print(f"Name: {name}")
print(f"Bio: {bio}")
print(f"Followers: {followers}")
