
import json
import os
import random
import urllib.request

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@deadflyers"

with open("posts.json", "r", encoding="utf-8") as file:
    posts = json.load(file)

message = random.choice(posts)

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = json.dumps({
    "chat_id": CHANNEL,
    "text": message
}).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

if not result.get("ok"):
    raise Exception(result)

print("Post published successfully!")
