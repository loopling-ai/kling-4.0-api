"""Kling 4.0 from images and a video it follows. Needs LOOPLING_API_KEY and the requests package.

Up to 15 references: 10 images and 5 videos, each a public http(s) URL. Each reference clip runs 3-30 s, 30 s in all.
Images add nothing to the price. With a reference video, its seconds and the clip's all bill at the lower reference-video
rate, the reference counted for at least the clip's length.
The files here are ones we host (two images and a 4-second clip): put your own links in their place.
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
        "prompt": "The hot-air balloon in the first image drifts along the sea cliff in the second, with the camera move of the clip",
        "reference_image_urls": [
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/balloon.webp",
            "https://raw.githubusercontent.com/loopling-ai/comfyui-loopling-video/main/docs/references/sea-cliff.webp",
        ],
        "reference_video_urls": ["https://raw.githubusercontent.com/loopling-ai/muse-video-2-api/main/assets/muse-video-2-balloon-sea-cliff.mp4"],
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 4,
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

with open("balloon.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
