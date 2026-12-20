
import os
import json
import urllib.request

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
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        print("Discord test successful:", response.status)

if __name__ == "__main__":
    send_test()
