#!/usr/bin/env python3
"""
YouTube to MP3 Converter
Downloads YouTube videos and converts them to high-quality MP3 files.
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path


def check_dependencies():
    """Check if yt-dlp and ffmpeg are installed."""
    # Try yt-dlp command first, then fall back to python -m yt_dlp
    yt_dlp_cmd = None
    try:
        subprocess.run(['yt-dlp', '--version'], 
                      capture_output=True, check=True)
        yt_dlp_cmd = 'yt-dlp'
    except (subprocess.CalledProcessError, FileNotFoundError):
        try:
            subprocess.run([sys.executable, '-m', 'yt_dlp', '--version'], 
                          capture_output=True, check=True)
            yt_dlp_cmd = [sys.executable, '-m', 'yt_dlp']
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("Error: yt-dlp is not installed.")
            print("Install it with: pip install yt-dlp")
            return False
    
    try:
        subprocess.run(['ffmpeg', '-version'], 
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: ffmpeg is not installed.")
        print("Download from: https://ffmpeg.org/download.html")
        return False
    
    return True


def get_yt_dlp_command():
    """Get the correct yt-dlp command (either 'yt-dlp' or 'python -m yt_dlp')."""
    try:
        subprocess.run(['yt-dlp', '--version'], 
                      capture_output=True, check=True)
        return 'yt-dlp'
    except (subprocess.CalledProcessError, FileNotFoundError):
        return [sys.executable, '-m', 'yt_dlp']


def download_audio(url, output_dir='output', quality='best'):
    """
    Download YouTube video and convert to MP3.
    
    Args:
        url: YouTube video URL
        output_dir: Directory to save MP3 files
        quality: Audio quality preference ('best', 'worst', or format code)
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    yt_dlp_cmd = get_yt_dlp_command()
    
    # yt-dlp options for best quality audio
    yt_dlp_options = [
        *([yt_dlp_cmd] if isinstance(yt_dlp_cmd, str) else yt_dlp_cmd),
        '--extract-audio',
        '--audio-format', 'mp3',
        '--audio-quality', '0',  # 0 = best quality (VBR)
        '--format', 'bestaudio[ext=m4a]/bestaudio/best',  # Get best audio format available
        '--output', str(output_path / '%(title)s.%(ext)s'),
        '--no-playlist',  # Only download single video, not playlist
        '--extractor-args', 'youtube:player_client=default',  # Avoid JS runtime requirement
        url
    ]
    
    print(f"Downloading and converting: {url}")
    print(f"Output directory: {output_path.absolute()}")
    
    try:
        result = subprocess.run(yt_dlp_options, check=True, 
                              capture_output=True, text=True)
        print("\n" + result.stdout)
        print("\nConversion completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\nError during download/conversion:")
        print(e.stderr)
        return False


def main():
    parser = argparse.ArgumentParser(
        description='YouTube to MP3 Converter'
    )
    parser.add_argument('url', help='YouTube video URL')
    parser.add_argument('-o', '--output', default='output',
                       help='Output directory (default: output)')
    
    args = parser.parse_args()
    
    if not check_dependencies():
        sys.exit(1)
    
    success = download_audio(args.url, args.output)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()

