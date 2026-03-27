import yt_dlp
import whisper
import pandas as pd
from tqdm import tqdm
import os
import time
import random

print("===== SCRIPT STARTED =====")
print("Working directory:", os.getcwd())

# -----------------------------
# SETTINGS
# -----------------------------
channel_url = "https://www.youtube.com/@sharanindialife/videos"

keywords = [
    "diabetes", "insulin", "blood sugar", "hba1c", "prediabetes",
    "type 2", "type 1", "reverse", "reversal",
    "bp", "blood pressure", "hypertension",
    "cholesterol", "medicine", "medication",
    "retreat", "healing", "health", "sugar", "glucose"
]

# ? changed to CSV
output_file = "/home/bikramjit/sdt/allout.csv"

# -----------------------------
# LOAD WHISPER MODEL
# -----------------------------
print("Loading Whisper model...")
model = whisper.load_model("base")
print("Whisper model loaded")

# -----------------------------
# SCAN CHANNEL
# -----------------------------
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
                print("Matched video:", e["title"])
                videos.append({
                    "title": e["title"],
                    "id": e["id"]
                })

print("\nTotal matched videos:", len(videos))

# -----------------------------
# LOAD EXISTING FILE (RESUME)
# -----------------------------
if os.path.exists(output_file):
    # ? changed to read_csv
    df_existing = pd.read_csv(output_file)
    data = df_existing.to_dict("records")
    processed_ids = [row["url"].split("=")[-1] for row in data]
    print("Resuming. Already processed:", len(processed_ids))
else:
    data = []
    processed_ids = []

# -----------------------------
# START PROCESSING
# -----------------------------
print("\nStarting transcription...")

for v in tqdm(videos):

    if v["id"] in processed_ids:
        print("Skipping already processed:", v["title"])
        continue

    video_url = f"https://www.youtube.com/watch?v={v['id']}"

    print("\n--------------------------------")
    print("Processing:", v["title"])
    print("URL:", video_url)

    try:
        time.sleep(random.randint(2, 5))

        ydl_opts = {
            "format": "bestaudio",
            "outtmpl": "%(id)s.%(ext)s",
            "noplaylist": True,
            "nocheckcertificate": True,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav"
            }]
        }

        print("Downloading audio...")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])

        audio_file = f"{v['id']}.wav"
        print("Audio downloaded:", audio_file)

        print("Starting transcription...")
        result = model.transcribe(audio_file)
        print("Transcription complete")

        record = {
            "title": v["title"],
            "url": video_url,
            "transcript": result["text"]
        }

        data.append(record)

        # SAVE PROGRESS EVERY VIDEO
        df = pd.DataFrame(data)
        # ? changed to to_csv
        df.to_csv(output_file, index=False, encoding="utf-8-sig")
        print("Progress saved to:", output_file)

        os.remove(audio_file)

    except Exception as e:
        print("Error processing:", v["title"])
        print("Error:", e)

print("\n===== SCRIPT FINISHED =====")
print("Final CSV saved to:", output_file)