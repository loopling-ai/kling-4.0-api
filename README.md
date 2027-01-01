# Kling 4.0 API

loopling sells the Kling 4.0 API pay as you go, with no subscription: <!-- prices:start line model=kling-4.0 -->$0.0905 a second at 720p and $0.1355 at 1080p<!-- prices:end -->, sound on or off at the same price, <!-- prices:start below model=kling-4.0 -->42%<!-- prices:end --> below the official price. Kling's own API price: $0.157 and $0.235.

**Same model. Less per second.**
Kling 4.0 by REST API: a prompt, a first and a last frame, or up to 15 images and videos it follows, in; an MP4 with sound out. One key, three calls.

[In Claude Code, Codex and Cursor](#kling-40-mcp-server-for-claude-code-codex-and-cursor) · [Get a key](https://loopling.ai/developers/keys) · [Model page](https://loopling.ai/developers/models/kling-4.0) · [Every price](https://loopling.ai/developers/pricing) · [API docs](https://loopling.ai/developers/docs/create-video-generation)

## Kling 4.0 API price per second

<!-- prices:start official models=kling-4.0 -->
| Model | Resolution | Official price | loopling | Below official |
| --- | --- | ---: | ---: | ---: |
| Kling 4.0 | 720p | $0.1570 | $0.0905 | 42% |
| Kling 4.0 | 1080p | $0.2350 | $0.1355 | 42% |

US dollars per second of video, audio included. Ours from [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027; the official prices from the makers' own pages.
<!-- prices:end -->

A 5-second clip: <!-- prices:start clip5 model=kling-4.0 -->$0.46 at 720p and $0.68 at 1080p<!-- prices:end -->. 30 seconds, in one clip: <!-- prices:start clip model=kling-4.0 seconds=30 -->$2.72 at 720p and $4.07 at 1080p<!-- prices:end -->.
A first frame, a last frame or a reference image adds nothing.

**With a reference video**, every second bills at the lower reference-video rate, <!-- prices:start line model=kling-4.0 rate=with_video -->$0.0723 a second at 720p and $0.1085 at 1080p<!-- prices:end -->: the clip's seconds plus the reference's, the reference counted for at least the clip's length. So a 5-second clip with a 4-second reference bills 10 seconds: <!-- prices:start cost model=kling-4.0 resolution=720p seconds=10 rate=with_video -->$0.73<!-- prices:end --> at 720p.

The official price is Kling's own API price for Kling 4.0, on [Kling's pricing page](https://kling.ai/document-api/pricing/base/video).

What a video costs, from 5 seconds to a minute, with Kling 4.5 beside Kling 4.0: [Kling API pricing](https://loopling.ai/developers/guides/kling-api-pricing).

The live list, no key needed:

```bash
curl https://loopling.ai/v1/models
```

## At a glance

| | Kling 4.0 |
| --- | --- |
| `model` | `kling-4.0` |
| Length | 4–30 s, whole seconds (5 when you leave it out) |
| Resolution | `720p` or `1080p` (`720p` when you leave it out) |
| Frame | 24 fps |
| Aspect ratio | `21:9`, `16:9`, `1:1`, `9:16`, or `adaptive` with a first frame |
| Starts from | Text, a first frame, a first and a last frame, or references |
| References | Up to 15: 10 images and 5 videos. Frames or references, not both |
| Reference clips | 3–30 s each, 30 s in all |
| Images | Up to 30 MB each, 300–6,000 px a side |
| Prompt | Always required, up to <!-- prices:start chars model=kling-4.0 -->11,000<!-- prices:end --> characters |
| Sound | On, unless you send `generate_audio: false` |

## What it does not take

Each of these answers `400` before anything is charged, with a sentence that says what to send instead.

- **No 480p and no 4K.** `720p` or `1080p`. Kling renders 4K; this API stops at 1080p.
- **No reference audio.** Describe the sound in the prompt.
- **No frames beside references.** Choose one, or send the frame as one of `reference_image_urls`.
- **No 4:3 or 3:4.** Four fixed ratios: `21:9`, `16:9`, `1:1` and `9:16`.
- **No edit, no extend, no draft.** Kling 4.0 makes new clips only here. Seedance 2.6 edits and extends: [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api).
- **No clip without a prompt.** A frame or a reference alone is not enough.

Every model's limits: [Models & pricing](https://loopling.ai/developers/docs/models).

## Quickstart

### Kling 4.0 MCP server for Claude Code, Codex and Cursor

Add our MCP server, sign in with your browser, and ask for a clip in the chat, from words or from your own pictures. You need no API key, only one top-up, from $10.

Claude Code: run this in a terminal, then type `/mcp` in Claude Code, pick loopling and sign in.

```bash
claude mcp add --transport http --scope user loopling https://loopling.ai/mcp
```

Codex: run this in a terminal, then sign in on the page it opens.

```bash
codex mcp add loopling --url https://loopling.ai/mcp
```

Cursor, Gemini CLI, Claude's chat, and how to set what each may spend: [video and image generation MCP server](https://github.com/loopling-ai/video-generation-mcp).

### Kling 4.0 from your own code

You need a loopling account with one completed top-up, then a key from [API keys](https://loopling.ai/developers/keys). Set it as `LOOPLING_API_KEY`.

As pasted, each quickstart makes one 5-second clip at 720p: <!-- prices:start cost model=kling-4.0 resolution=720p seconds=5 -->$0.46<!-- prices:end -->. Send `"resolution": "1080p"` and it costs <!-- prices:start cost model=kling-4.0 resolution=1080p seconds=5 -->$0.68<!-- prices:end -->.

### curl

It submits, prints the id, reads the status every 5 seconds, then saves the MP4. After a 429, a 5xx or a lost connection it reads again. It needs `curl` and `jq`. Stopped it early? The clip is still made: [read it by its id](https://loopling.ai/developers/docs/get-video-generation).

```bash
R=$(curl -sS https://loopling.ai/v1/video/generations \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kling-4.0",
    "prompt": "A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.",
    "aspect_ratio": "16:9",
    "resolution": "720p",
    "duration": 5
  }')
ID=$(printf '%s' "$R" | jq -r '.id // empty')
echo "${ID:-$R}"

s=${ID:+queued}
while [ "$s" = queued ] || [ "$s" = running ]; do
  sleep 5
  R=$(curl -sS -w '%{http_code}' https://loopling.ai/v1/video/generations/$ID \
    -H "Authorization: Bearer $LOOPLING_API_KEY")
  case "$R" in *429|*5??) continue ;; esac
  s=$(printf '%s' "${R%???}" | jq -r '.error.message // .status')
  s=${s:-running}
done

[ "$s" = succeeded ] && curl -fL https://loopling.ai/v1/video/generations/$ID/content \
  -H "Authorization: Bearer $LOOPLING_API_KEY" \
  -o boat.mp4
[ -z "$ID" ] || [ "$s" = succeeded ] || echo "Generation $ID ended: $s"
```

### Python

```python
import os
import time

import requests

API = "https://loopling.ai/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"}

# 1. Submit
res = requests.post(
    API,
    headers=HEADERS,
    json={
        "model": "kling-4.0",
        "prompt": "A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.",
        "aspect_ratio": "16:9",
        "resolution": "720p",
        "duration": 5,
    },
)
res.raise_for_status()
generation_id = res.json()["id"]
print("Submitted", generation_id)

# 2. Poll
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

# 3. Download. The link is valid for 7 days.
with open("boat.mp4", "wb") as f:
    f.write(requests.get(gen["video"]["url"]).content)
```

### Node

Node 18 or later. No package to install.

```javascript
import fs from 'node:fs'

const API = 'https://loopling.ai/v1/video/generations'
const key = process.env.LOOPLING_API_KEY
if (!key) throw new Error('Set LOOPLING_API_KEY first.')
const headers = { Authorization: `Bearer ${key}` }

// 1. Submit
const res = await fetch(API, {
  method: 'POST',
  headers: { ...headers, 'Content-Type': 'application/json' },
  body: JSON.stringify({
    model: 'kling-4.0',
    prompt: 'A paper boat drifts down a rain-soaked street at dusk, the camera low beside it; rain on stone, a far-off tram bell.',
    aspect_ratio: '16:9',
    resolution: '720p',
    duration: 5,
  }),
})
const generation = await res.json()
if (!res.ok) throw new Error(generation.error?.message ?? `HTTP ${res.status}`)
console.log('Submitted', generation.id)

// 2. Poll
let gen
for (;;) {
  const poll = await fetch(`${API}/${generation.id}`, { headers })
  if (poll.status >= 429) { // on a 429 or a 5xx, read again
    await new Promise((r) => setTimeout(r, 5000))
    continue
  }
  gen = await poll.json()
  if (!poll.ok) throw new Error(gen.error?.message ?? `HTTP ${poll.status}`)
  if (gen.status === 'succeeded') break
  if (gen.status === 'failed' || gen.status === 'cancelled') throw new Error(gen.error?.message ?? gen.status)
  await new Promise((r) => setTimeout(r, 5000))
}

// 3. Download. The link is valid for 7 days.
const file = await fetch(gen.video.url)
await fs.promises.writeFile('boat.mp4', Buffer.from(await file.arrayBuffer()))
```

### From a first and a last frame, in Python

Both are public `http` or `https` images. The clip opens on the first and closes on the last. Send `first_frame_url` alone to set only the opening. Send `aspect_ratio` too: each frame is cut to that shape, from its centre.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 5 seconds at 720p: <!-- prices:start cost model=kling-4.0 resolution=720p seconds=5 -->$0.46<!-- prices:end -->. The two frames are stills we host; put your own links in their place.

### From images and a video, in Python

Images set who and what, a video sets the motion. Each is a public `http` or `https` URL. Say in the prompt what each one is.

```python
import os

import requests

res = requests.post(
    "https://loopling.ai/v1/video/generations",
    headers={"Authorization": f"Bearer {os.environ['LOOPLING_API_KEY']}"},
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
print(res.json()["id"])  # poll it as in the quickstart
```

As pasted, 4 seconds at 720p with a 4-second reference clip, 8 seconds at the reference-video rate: <!-- prices:start cost model=kling-4.0 resolution=720p seconds=8 rate=with_video -->$0.58<!-- prices:end -->. With the two images alone, <!-- prices:start cost model=kling-4.0 resolution=720p seconds=4 -->$0.37<!-- prices:end -->. The images and the clip are files we host; put your own links in their place.

## Examples

The same code as files: [`quickstart.sh`](examples/quickstart.sh), [`quickstart.py`](examples/quickstart.py), [`quickstart.mjs`](examples/quickstart.mjs), [`frames_to_video.py`](examples/frames_to_video.py) and [`references_to_video.py`](examples/references_to_video.py).

## Questions

### What is Kling 4.0?

Kling 4.0 is Kuaishou's video model. It turns text, a first frame, a first and a last frame, or up to 15 references into a clip of 4–30 seconds at up to 1080p, with sound on or off. On the loopling API, its model id is `kling-4.0`.

### What does the Kling 4.0 API cost per second?

Kling 4.0 costs <!-- prices:start line model=kling-4.0 -->$0.0905 a second at 720p and $0.1355 at 1080p<!-- prices:end -->, with sound or without. Each clip is billed per delivered second, rounded up to the cent once.

### How much below Kling's own price is it?

<!-- prices:start below model=kling-4.0 -->42%<!-- prices:end -->, at both sizes. Kling's own API price for Kling 4.0 is $0.157 a second at 720p and $0.235 at 1080p.

### What does a 5-second, 10-second or 30-second Kling 4.0 video cost?

A 5-second clip costs <!-- prices:start clip model=kling-4.0 seconds=5 -->$0.46 at 720p and $0.68 at 1080p<!-- prices:end -->. A 10-second clip costs <!-- prices:start clip model=kling-4.0 seconds=10 -->$0.91 at 720p and $1.36 at 1080p<!-- prices:end -->. A 30-second clip costs <!-- prices:start clip model=kling-4.0 seconds=30 -->$2.72 at 720p and $4.07 at 1080p<!-- prices:end -->.

### What does a reference video cost?

With one, the clip's seconds and the reference's all bill at the reference-video rate, <!-- prices:start line model=kling-4.0 rate=with_video -->$0.0723 a second at 720p and $0.1085 at 1080p<!-- prices:end -->, and the reference counts for at least the clip's length. A 10-second clip with a 10-second reference bills 20 seconds: <!-- prices:start cost model=kling-4.0 resolution=720p seconds=20 rate=with_video -->$1.45<!-- prices:end --> at 720p and <!-- prices:start cost model=kling-4.0 resolution=1080p seconds=20 rate=with_video -->$2.17<!-- prices:end --> at 1080p. Reference images add nothing.

### What does $10 buy?

About <!-- prices:start buys model=kling-4.0 usd=10 -->110 seconds at 720p or 73 at 1080p<!-- prices:end -->. $10 is the smallest top-up.

### How do I get a Kling 4.0 API key?

Sign in at [loopling.ai](https://loopling.ai/developers/keys) with Google or an emailed link, make one top-up, and create a key. No waitlist and no contract. Then send `"model": "kling-4.0"` to `POST /v1/video/generations`.

### Kling 4.0 or Kling 4.5 on the API: what differs?

Kling 4.0 takes references, up to 10 images and 5 videos; Kling 4.5 takes text and frames only. Kling 4.0 runs 4–30 seconds with sound on or off; Kling 4.5 runs 3–45 seconds, always with sound. Kling 4.0 renders <!-- prices:start sizes model=kling-4.0 -->720p and 1080p<!-- prices:end -->, Kling 4.5 <!-- prices:start sizes model=kling-4.5 -->480p and 1080p<!-- prices:end -->. Per second at 1080p: <!-- prices:start rate model=kling-4.0 resolution=1080p -->$0.1355<!-- prices:end --> on Kling 4.0 and <!-- prices:start rate model=kling-4.5 resolution=1080p -->$0.1398<!-- prices:end --> on Kling 4.5. Both are on the same key, with the same request: [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api).

### How long can a Kling 4.0 clip be, and at what resolution?

4 to 30 seconds, in whole seconds, in one request, at <!-- prices:start sizes model=kling-4.0 -->720p and 1080p<!-- prices:end -->, 24 frames a second, in `21:9`, `16:9`, `1:1` or `9:16`, or `adaptive` with a first frame.

### Can Kling 4.0 start from an image, or end on one?

Both. Send `first_frame_url`, and `last_frame_url` beside it to set the ending, with a prompt. A frame adds nothing to the price.

### Can I turn the sound off?

Yes: `"generate_audio": false`. The price is the same.

### Can I call Kling 4.0 from Python or ComfyUI?

Yes. From Python, send `POST /v1/video/generations` with `"model": "kling-4.0"` and poll the id it returns: the [Python quickstart](#python) above is the whole script, and the [Python guide](https://loopling.ai/developers/docs/python) has more. In ComfyUI, the loopling Video nodes ([comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video)) list `kling-4.0` in their model dropdown and run on the same API key.

### Can Kling 4.0 edit or extend a clip?

Not on this API: it makes new clips only. Seedance 2.6 does both, on the same key.

### Is Kling 4.0 on OpenRouter?

No: [OpenRouter's list of video models](https://openrouter.ai/api/v1/videos/models) does not hold it. Code written for OpenRouter runs here: send the same request to `https://loopling.ai/v1/videos`, with a loopling key and `"model": "kling-4.0"`. [Step by step](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/openrouter-video-generation-alternative.md).

### Can I keep my Replicate or fal code with Kling 4.0?

Yes. Change the address and the key. The model keeps its name. [From Replicate](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/replicate-alternative-for-video-generation.md) · [From fal](https://github.com/loopling-ai/openai-compatible-video-api/blob/main/docs/fal-ai-alternative-for-video-generation.md)

### Can I call Kling 4.0 with the OpenAI SDK?

Yes. Set the address, the key and the model:

```python
import os

from openai import OpenAI

client = OpenAI(base_url="https://loopling.ai/v1", api_key=os.environ["LOOPLING_API_KEY"])
video = client.videos.create_and_poll(
    model="kling-4.0",
    prompt="A paper lantern drifting over a night harbour, slow dolly in",
    seconds="8",
    size="1280x720",
)
client.videos.download_content(video.id).write_to_file("lantern.mp4")
```

As pasted: 8 seconds at 720p, <!-- prices:start cost model=kling-4.0 resolution=720p seconds=8 -->$0.73<!-- prices:end -->.

## What you don't pay for

- A failed generation. It reads `failed` with `ink_charged: 0`.
- A deposit or a processing fee.
- Credit that expires. Yours doesn't.

Clips carry no watermark and are kept until you delete them.

## Same key, other models

<!-- prices:start siblings self=kling-4.0 -->
| Model | `model` | From, per second | Length | Code |
| --- | --- | ---: | --- | --- |
| Wan 3.0 | `wan-3.0` | $0.0770 at 720p | 4–15 s | [Model page](https://loopling.ai/developers/models/wan-3.0) |
| MAGI-2.5 | `magi-2.5` | $0.0770 at 1080p | 4–30 s | [Model page](https://loopling.ai/developers/models/magi-2.5) |
| PixVerse V7 | `pixverse-v7` | $0.0270 at 480p | 4–60 s | [pixverse-v7-api](https://github.com/loopling-ai/pixverse-v7-api) |
| Gemini Omni 1.2 Flash | `omni-1.2-flash` | $0.0535 at 720p | 3–15 s | [Model page](https://loopling.ai/developers/models/omni-1.2-flash) |
| Seedance 2.6 | `seedance-2.6` | $0.1690 at 720p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Seedance 2.6 Flash | `seedance-2.6-flash` | $0.0384 at 480p | 4–30 s | [seedance-2.6-api](https://github.com/loopling-ai/seedance-2.6-api) |
| Muse Video 2 | `muse-video-2` | $0.0616 at 720p | 4–30 s | [muse-video-2-api](https://github.com/loopling-ai/muse-video-2-api) |
| Kling 4.5 | `kling-4.5` | $0.0295 at 480p | 3–45 s | [kling-4.5-api](https://github.com/loopling-ai/kling-4.5-api) |
| Seedance 2.0 Mini | `seedance-2.0-mini` | $0.0270 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| HappyWan | `happywan` | $0.0385 at 480p | 2–45 s | [happywan-api](https://github.com/loopling-ai/happywan-api) |
| MAGI-2 | `magi-2` | $0.0616 at 1080p | 4–30 s | [magi-2-api](https://github.com/loopling-ai/magi-2-api) |
| Seedance 2.5 Flash | `seedance-2.5-flash` | $0.0517 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.5 | `seedance-2.5` | $0.0775 at 480p | 4–30 s | [seedance-2.5-api](https://github.com/loopling-ai/seedance-2.5-api) |
| Seedance 2.0 | `seedance-2.0` | $0.0541 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |
| Seedance 2.0 Fast | `seedance-2.0-fast` | $0.0375 at 480p | 4–15 s | [seedance-2.0-api](https://github.com/loopling-ai/seedance-2.0-api) |

All of them as ComfyUI nodes: [comfyui-loopling-video](https://github.com/loopling-ai/comfyui-loopling-video). The finished film from your script or a brief, on the same key: [loopling 1.1](https://github.com/loopling-ai/ai-film-generator-api). From [`/v1/models`](https://loopling.ai/v1/models), read on January 1, 2027.
<!-- prices:end -->

---

loopling is an independent API provider, not affiliated with the models' makers.
