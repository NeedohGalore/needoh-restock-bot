
import os
import json
import urllib.request

WEBHOOK = os.environ.get("DISCORD_WEBHOOK_URL")

MAX_PRICE = 20.00

EXCLUDED = ["fuzz balls", "nice cubes"]


def qualifies(product):
    name = product["name"].lower()

    if any(item in name for item in EXCLUDED):
        return False

    if float(product["price"]) > MAX_PRICE:
        return False

    return product.get("in_stock", False)


def send_discord_alert(product):
    if not WEBHOOK:
        print("Discord webhook is not configured.")
        return

    message = (
        "🧸 **NeeDoh Restock Alert!**\n"
        f"Product: {product['name']}\n"
        f"Price: ${product['price']:.2f}\n"
        f"Amazon: {product['url']}"
    )

    data = json.dumps({"content": message}).encode("utf-8")

    request = urllib.request.Request(
        WEBHOOK,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        print("Discord notification sent:", response.status)


if __name__ == "__main__":
    print("NeeDoh notification system started.")
    print("Maximum price: $20")
    print("Excluded products:", EXCLUDED)
