import os
import subprocess
import sys
from pathlib import Path
import argparse

def download_audio(youtube_url, output_filename):
    """Download audio in m4a format from YouTube."""
    try:
        subprocess.run([
            "yt-dlp",
            "-f", "ba[ext=m4a]",
            "-x",
            "--audio-format", "m4a",
            "--output", output_filename,
            youtube_url
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error downloading audio: {e}")
        sys.exit(1)

def create_ringtone(input_file, output_file, start_time, duration):
    """Create a ringtone with fade-in and fade-out effects."""
    try:
        fade_in_start = start_time
        fade_in_duration = 2

        fade_out_start = start_time + duration - fade_in_duration
        fade_out_duration = 2

        subprocess.run([
            "ffmpeg",
            "-i", input_file,
            "-f", "mp4",
            "-c:a", "aac",
            "-y",
            "-ss", str(start_time),
            "-t", str(duration),
            "-af",
            f"afade=t=in:st={fade_in_start}:d={fade_in_duration},afade=t=out:st={fade_out_start}:d={fade_out_duration}",
            output_file
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error creating ringtone: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("youtube_url", help="YouTube video URL")
    parser.add_argument("start_time", type=int, help="Start time in seconds")
    parser.add_argument("duration", type=int, help="Duration of the ringtone in seconds")

    args = parser.parse_args()

    youtube_url = args.youtube_url
    start_time = args.start_time
    duration = args.duration

    # File paths
    temp_audio_file = "audio.m4a"
    output_ringtone_file = "ringtone.m4r"

    print("Downloading audio from YouTube...")
    download_audio(youtube_url, temp_audio_file)

    print("Creating ringtone...")
    create_ringtone(temp_audio_file, output_ringtone_file, start_time, duration)

    # Cleanup temporary audio file
    Path(temp_audio_file).unlink(missing_ok=True)

    print(f"Ringtone saved as {output_ringtone_file}")

if __name__ == "__main__":
    main()