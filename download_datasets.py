"""
Helper script to download the full SEAR defence-noise and clean-speech dataset
from Google Drive into the local ./datasets/ directory.

Usage:
    pip install gdown
    python scripts/download_datasets.py
"""

import os
import subprocess
import sys

# Replace with your shared Google Drive folder URL (Anyone with the link -> Viewer)
GOOGLE_DRIVE_FOLDER_URL = "https://drive.google.com/drive/folders/YOUR_FOLDER_ID_HERE"
OUTPUT_DIR = "datasets"


def main():
    if "YOUR_FOLDER_ID_HERE" in GOOGLE_DRIVE_FOLDER_URL:
        print("Please update GOOGLE_DRIVE_FOLDER_URL in scripts/download_datasets.py with your shared Drive link.")
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Downloading dataset from Google Drive into ./{OUTPUT_DIR}/ ...")
    subprocess.run(
        [sys.executable, "-m", "gdown", "--folder", GOOGLE_DRIVE_FOLDER_URL, "-O", OUTPUT_DIR],
        check=True,
    )
    print("Download complete.")


if __name__ == "__main__":
    main()
