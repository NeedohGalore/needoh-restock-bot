
import os
import json
import urllib.request
from urllib.error import HTTPError

WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL")

def send_test():
    if not WEBHOOK:
        raise RuntimeError("Discord webhook secret is missing")

    message = {
        "content": "🧸 NeeDoh Bot Connected! Your Discord alerts are working!"
    }

    data = json.dumps(message).encode("utf-8")

    request = urllib.request.Request(
        WEBHOOK,
        data=data,
        headers={
    "Content-Type": "application/json",
    "User-Agent": "NeeDohRestockMonitor/1.0"
},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            print("Discord test successful:", response.status)

    except HTTPError as error:
        print("Discord HTTP error:", error.code)
        print("Discord response:", error.read().decode("utf-8", "replace"))
        raise

if __name__ == "__main__":
    send_test()
