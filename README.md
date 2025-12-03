# YouTube to MP3 Converter

A high-quality YouTube to MP3 converter that prioritizes audio quality.

## Features

- Downloads best available audio quality from YouTube
- Converts to MP3 with variable bitrate (VBR) for optimal quality
- Uses yt-dlp for reliable downloads
- Uses ffmpeg for high-quality audio conversion

## Prerequisites

1. **Python 3.7+**
2. **ffmpeg** - Download from [ffmpeg.org](https://ffmpeg.org/download.html)
   - Windows: Download and add to PATH, or use: `winget install ffmpeg`
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg` (or equivalent)

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Ensure ffmpeg is installed and accessible in your PATH.

## Usage

Basic usage:
```bash
python converter.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

Specify output directory:
```bash
python converter.py "https://www.youtube.com/watch?v=VIDEO_ID" -o "my_music"
```

## Audio Quality

The converter uses:
- Best available audio format from YouTube (usually opus or m4a)
- MP3 conversion with VBR (Variable Bitrate) at quality level 0 (best)
- Typically results in 192-320 kbps MP3 files depending on source quality

## Notes

- Only downloads single videos (not playlists)
- Output files are saved with the video title as filename
- If a file already exists, yt-dlp will add a number suffix

