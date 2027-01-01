"""Kling 4.0 from a first and a last frame. Needs LOOPLING_API_KEY and the requests package.

Both frames are public http(s) images, cut to the aspect_ratio you send. Send first_frame_url alone to set only the opening.
The two here are stills we host: put your own links in their place.
"""
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "kling-4.0",
        "prompt": "The girl lets the kite go and the camera lifts past it, out over the sea, to the hot-air balloon of the last frame",
        "first_frame_url": "https://raw.githubusercontent.com/loopling-ai/kling-4.5-api/main/assets/kling-4.5-red-kite.webp",
        "last_frame_url": "https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.webp",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

while True:
    poll = requests.get(f"{API}/{generation_id}", headers=HEADERS)
    if poll.status_code >= 429:  # on a 429 or a 5xx, read again
        time.sleep(5)
        continue
    poll.raise_for_status()
    gen = poll.json()
    if gen["status"] == "succeeded":
        break
    if gen["status"] in ("failed", "cancelled"):
        raise RuntimeError((gen.get("error") or {}).get("message", gen["status"]))
    time.sleep(5)

with open("kite.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
