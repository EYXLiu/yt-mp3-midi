
import yt_dlp
import os
import shutil

DOWNLOAD_DIR = "downloads"

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

url = "https://www.youtube.com/watch?v=MSOa-svN224"

ydl_opts = {
    "format": "bestaudio/best",
    "outtmpl": f"{DOWNLOAD_DIR}/%(title)s.%(ext)s",
    'ffmpeg_location': '/opt/homebrew/bin/ffmpeg',
    
    "writethumbnail": True,

    
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        },
        {
            "key": "FFmpegThumbnailsConvertor",
            "format": "jpg",
        },
        {
            "key": "EmbedThumbnail",
        },
        {
            "key": "FFmpegMetadata",
            "add_metadata": True,
        },
    ],

    "postprocessor_args": {
        "ffmpeg": [
            "-id3v2_version", "3",
            "-write_id3v1", "1",
        ]
    },


    "addmetadata": True,
}

with yt_dlp.YoutubeDL({"quiet": True}) as ydl:
    info = ydl.extract_info(url, download=False)

    title = info.get("title")
    thumbnail = info.get("thumbnail")
    uploader = info.get("uploader")
    duration = info.get("duration")

    print("\n========== VIDEO PREVIEW ==========")
    print(f"Title: {title}")
    print(f"Uploader: {uploader}")
    print(f"Duration: {duration} seconds")
    print(f"Thumbnail: {thumbnail}")
    print("===================================\n")

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

print("\nDownload complete!")
