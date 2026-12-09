import requests

actor = "saturdayafternoondreamcasters.com"   # start with YOUR OWN handle

url = "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile"
r = requests.get(url, params={"actor": actor})
profile = r.json()

print("DISPLAY NAME:", profile.get("displayName"))
print("BIO:",          profile.get("description"))
print()
print("LINKS:",        profile.get("links", []))
