# Video Downloader

A simple Python script to download videos using yt-dlp with support for MP4 (default) and MP3 formats.

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Download as MP4 (default):
```bash
python video_downloader.py <VIDEO_URL>
```

### Download as MP3:
```bash
python video_downloader.py <VIDEO_URL> --type mp3
# or
python video_downloader.py <VIDEO_URL> -f mp3
```

### Specify output directory:
```bash
python video_downloader.py <VIDEO_URL> -o my_downloads
```

## Examples

```bash
# Download video as MP4
python video_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Download audio as MP3
python video_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -f mp3

# Download to custom directory
python video_downloader.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -o videos
```

## Features

- Default format: MP4 (video)
- Optional format: MP3 (audio only)
- Custom output directory support
- Automatic directory creation
- Best quality downloads

