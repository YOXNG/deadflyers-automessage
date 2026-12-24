

import json
import os
import random
import urllib.request
import html

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@deadflyers"

with open("posts.json", "r", encoding="utf-8") as file:
    posts = json.load(file)

state_file = "state.json"

with open(state_file, "r", encoding="utf-8") as file:
    used = json.load(file)

if not posts:
    raise Exception("No posts found!")

if len(used) >= len(posts):
    used = []

available = [i for i in range(len(posts)) if i not in used]
chosen = random.choice(available)
message = posts[chosen]

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = json.dumps({
    "chat_id": CHANNEL,
    "text": f"<b>{html.escape(message)}</b>",
    "parse_mode": "HTML"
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

used.append(chosen)

with open(state_file, "w", encoding="utf-8") as file:
    json.dump(used, file)

print("Bold post published and saved successfully!")
