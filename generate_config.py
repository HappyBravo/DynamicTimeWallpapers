import os
import re
import json
from math import floor

VIDEO_FOLDER = input("Enter the videos folder path : ") or "./videos"
assert os.path.exists(VIDEO_FOLDER)

OUTPUT_FILE = "schedule.json"

pattern = re.compile(
    r"(\d+)_vid_(.+)\.(mp4|webm|mov)$",
    re.IGNORECASE
)

files = []

for file in os.listdir(VIDEO_FOLDER):
    match = pattern.match(file)
    if match:
        seq = int(match.group(1))
        title = match.group(2)
        files.append({
            "sequence": seq,
            "file": file,
            "title": title
        })

files.sort(key=lambda x: x["sequence"])
count = len(files)
if count == 0:
    raise Exception("No matching video files found.")

minutes_per_video = floor((24 * 60) / count)

videos = []
for video in files:
    videos.append({
        "sequence": video["sequence"],
        "file": video["file"],
        "title": video["title"],
        "durationMinutes": minutes_per_video,
        "fit": "cover"
    })

config = {
    "videoFolder": "./videos",
    "dayStart": "06:30",
    "defaultFit": "cover",
    "fadeDuration": 2000,
    "updateIntervalMs": 100,
    "videos": videos
}

with open(OUTPUT_FILE, "w") as f:
    json.dump(config, f, indent=4)

print(f"Generated {OUTPUT_FILE}")