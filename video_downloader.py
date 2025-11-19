"""
YouTube downloader (MP4 or MP3)

This file is a ready-to-run Python script that uses yt-dlp to download
YouTube videos as MP4 or extract audio as MP3.

Usage examples:
  python youtube_downloader.py --url "https://youtu.be/VIDEO_ID" --type mp4
  python youtube_downloader.py --url "https://youtu.be/VIDEO_ID" --type mp3 --out downloads

Notes:
- Requires yt-dlp and ffmpeg installed on your system.
  pip install yt-dlp
  ffmpeg should be available on PATH (install from your package manager or ffmpeg.org)

- This environment cannot perform real network downloads. Use the script locally to download.

- The script includes a --simulate flag to print what would run without performing network activity.
"""

import argparse
import os
import sys
import shutil
from yt_dlp import YoutubeDL


def check_ffmpeg():
    """Return True if ffmpeg is available on PATH."""
    return shutil.which("ffmpeg") is not None


def download_video_or_audio(url, download_type="mp4", out_dir="downloads", simulate=False):
    os.makedirs(out_dir, exist_ok=True)

    # Use a dictionary to capture the filename from the progress hook or prepare_filename
    # However, a simpler way with yt-dlp is to use 'prepare_filename' on the info dict
    # But since we are downloading, we can trust the output template or use a hook.
    # For simplicity in this script, we will use a predictable filename or find the newest file.
    # BETTER APPROACH: Use 'paths' and 'outtmpl' to control output, and return the path.
    
    # We will use a specific output template to make it easier to find the file
    # But to support titles, we'll need to extract info first.
    
    ydl_opts = {
        "outtmpl": os.path.join(out_dir, "%(title)s.%(ext)s"),
        "noplaylist": True,
    }

    if download_type == "mp3":
        ydl_opts.update({
            "format": "bestaudio/best",
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
            "keepvideo": False,
        })
    else:  # mp4
        ydl_opts.update({
            "format": "bestvideo+bestaudio/best",
            "merge_output_format": "mp4",
        })

    if simulate:
        print("SIMULATION MODE: No network call will be made.")
        print(f"URL: {url}")
        print(f"Type: {download_type}")
        print(f"Output dir: {out_dir}")
        print("Options that would be used:\n", ydl_opts)
        return None

    # Warn about ffmpeg when mp3 requested
    if download_type == "mp3" and not check_ffmpeg():
        print("Warning: ffmpeg not found on PATH. MP3 conversion may fail.")

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        # Calculate the filename
        filename = ydl.prepare_filename(info)
        if download_type == "mp3":
            # prepare_filename returns the original extension (e.g. webm), but ffmpeg converts it
            # So we need to change the extension to mp3
            base, _ = os.path.splitext(filename)
            filename = base + ".mp3"
        
        return filename


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download YouTube video as mp4 or mp3 (audio)")
    parser.add_argument("url", help="YouTube video URL (positional)")
    parser.add_argument("-f", "--type", choices=["mp4", "mp3"], default="mp4", help="Download type: mp4 or mp3")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory")
    parser.add_argument("--simulate", action="store_true", help="Simulate the download (no network calls)")

    args = parser.parse_args()

    try:
        path = download_video_or_audio(args.url, args.type, args.output, simulate=args.simulate)
        if path:
            print(f"Successfully downloaded to: {path}")
    except Exception as e:
        print("Error:", e)
        sys.exit(1)
