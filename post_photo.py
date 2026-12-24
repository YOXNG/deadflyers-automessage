
import json
import os
import random
import urllib.request
import mimetypes
import uuid

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = "@deadflyers"

PHOTO_DIR = "photos"
STATE_FILE = "photo_state.json"

extensions = {".jpg", ".jpeg", ".png", ".webp"}

photos = [
    name for name in os.listdir(PHOTO_DIR)
    if os.path.splitext(name)[1].lower() in extensions
]

if not photos:
    raise Exception("No photos found!")

with open(STATE_FILE, "r", encoding="utf-8") as f:
    used = json.load(f)

available = [p for p in photos if p not in used]

if not available:
    used = []
    available = photos[:]

chosen = random.choice(available)
path = os.path.join(PHOTO_DIR, chosen)

boundary = "----TelegramBoundary" + uuid.uuid4().hex

parts = []

def add_field(name, value):
    parts.append(f"--{boundary}\r\n".encode())
    parts.append(
        f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode()
    )
    parts.append(value.encode("utf-8"))
    parts.append(b"\r\n")

add_field("chat_id", CHANNEL)
add_field("caption", '🩶🪽\n<a href="https://t.me/DeadFlyers"><b>Dead</b></a>')
add_field("parse_mode", "HTML")

mime = mimetypes.guess_type(path)[0] or "application/octet-stream"

parts.append(f"--{boundary}\r\n".encode())
parts.append(
    f'Content-Disposition: form-data; name="photo"; filename="photo"\r\n'.encode()
)
parts.append(f"Content-Type: {mime}\r\n\r\n".encode())

with open(path, "rb") as f:
    parts.append(f.read())

parts.append(b"\r\n")
parts.append(f"--{boundary}--\r\n".encode())

request = urllib.request.Request(
    f"https://api.telegram.org/bot{TOKEN}/sendPhoto",
    data=b"".join(parts),
    headers={"Content-Type": f"multipart/form-data; boundary={boundary}"}
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

if not result.get("ok"):
    raise Exception(result)

used.append(chosen)

with open(STATE_FILE, "w", encoding="utf-8") as f:
    json.dump(used, f, ensure_ascii=False, indent=2)

print(f"Photo published successfully: {chosen}")
