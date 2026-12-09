import websocket
import json

def on_message(ws, message):
    data = json.loads(message)
    if data.get("kind") != "commit":
        return

    commit = data["commit"]
    record = commit.get("record", {})
    desc = record.get("description")

    if desc and "altstream" in desc.lower():
	    print("FOUND:", data["did"], "|", desc[:90])

ws = websocket.WebSocketApp(
    "wss://jetstream2.us-east.bsky.network/subscribe?wantedCollections=app.bsky.actor.profile",
    on_message=on_message,
)


print("listening... press Ctrl + C to stop")
ws.run_forever()
