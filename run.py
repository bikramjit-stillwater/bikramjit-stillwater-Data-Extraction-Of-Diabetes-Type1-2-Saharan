import yt_dlp
import whisper
import pandas as pd
from tqdm import tqdm
import os
import time
import random

print("===== SCRIPT STARTED =====")
print("Working directory:", os.getcwd())

channel_url = "https://www.youtube.com/@sharanindialife/videos"

keywords = ["diabetes","insulin","blood sugar","hba1c"]

print("Loading Whisper model...")
model = whisper.load_model("base")
print("Whisper model loaded")

print("\nScanning channel...")

ydl_opts = {
    "quiet": True,
    "extract_flat": True
}

videos = []

with yt_dlp.YoutubeDL(ydl_opts) as ydl:

    info = ydl.extract_info(channel_url, download=False)

    print("Total videos found:", len(info["entries"]))

    for e in info["entries"]:
        if e:
            title = e["title"].lower()

            if any(k in title for k in keywords):

                print("Matched diabetes video:", e["title"])

                videos.append({
                    "title": e["title"],
                    "id": e["id"]
                })

print("\nTotal diabetes related videos:", len(videos))

data = []

print("\nStarting transcription...")

for v in tqdm(videos[:3]):   # test first with 3

    video_url = f"https://www.youtube.com/watch?v={v['id']}"
    audio_file = f"{v['id']}.wav"

    print("\n--------------------------------")
    print("Processing:", v["title"])
    print("URL:", video_url)

    try:

        time.sleep(random.randint(2,5))

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": v["id"],
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav"
            }],
            "noplaylist": True,
            "quiet": False
        }

        print("Downloading audio...")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

        print("Audio downloaded:", audio_file)

        print("Starting transcription...")

        result = model.transcribe(audio_file)

        print("Transcription complete")

        data.append({
            "title": v["title"],
            "url": video_url,
            "transcript": result["text"]
        })

        # cleanup audio file
        if os.path.exists(audio_file):
            os.remove(audio_file)

    except Exception as e:

        print("Error processing:", v["title"])
        print("Error:", e)

print("\nCreating Excel file...")

df = pd.DataFrame(data)

output_file = "/home/bikramjit/sdt/out.xlsx"

df.to_excel(output_file, index=False)

print("Excel saved to:", output_file)

print("===== SCRIPT FINISHED =====")