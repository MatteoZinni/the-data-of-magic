import os
import json
import requests
from datetime import datetime
from pathlib import Path

# Base endpoint for Scryfall bulk data
BASE_URL = "https://api.scryfall.com/bulk-data"

# Resolve current file path to build robust relative paths
CURRENT_FILE = Path(__file__).resolve()

# Project root is assumed to be two levels above this script
PROJECT_ROOT = CURRENT_FILE.parents[3]

# Directory where raw data will be stored
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Path to metadata file used to track dataset versions
METADATA_PATH = DATA_DIR / "bulk_metadata.json"

# Ensure required directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
METADATA_PATH.parent.mkdir(parents=True, exist_ok=True)

def load_previous_metadata():
    """
    Load metadata from previous runs.

    This file stores information about the last downloaded version
    of each dataset (e.g., updated_at timestamp).

    Returns:
        dict: Previously saved metadata or empty dict if not found.
    """
    if METADATA_PATH.exists():
        with open(METADATA_PATH, "r") as f:
            return json.load(f)
    return {}


def save_metadata(metadata):
    """
    Save updated metadata to disk.

    This allows future runs to detect whether new data is available.

    Args:
        metadata (dict): Dictionary containing dataset information.
    """
    with open(METADATA_PATH, "w") as f:
        json.dump(metadata, f, indent=4)


def fetch_bulk_data_info():
    """
    Fetch metadata about all available bulk datasets from Scryfall.

    Returns:
        list: List of dataset descriptors (type, size, updated_at, download_uri).
    """
    response = requests.get(BASE_URL)
    response.raise_for_status()  # Raise error if request failed
    return response.json()["data"]


def download_file(url, filepath):
    """
    Download a file from a given URL and save it locally.

    Args:
        url (str): Download URL
        filepath (Path): Destination path for the file
    """
    print(f"⬇️ Downloading {filepath.name}...")
    
    response = requests.get(url)
    response.raise_for_status()

    with open(filepath, "wb") as f:
        f.write(response.content)

    print(f"✅ Saved to {filepath}")