# 000 — Shaping the Vault
# Scryfall Bulk Data Utilities
#
# Purpose
# -------
# Provide reusable utility functions for interacting with Scryfall's
# Bulk Data API and managing local dataset files and metadata.
#
# Role in the project
# -------------------
# This module provides the supporting functions used by the Scryfall
# bulk data ingestion process. It handles API requests, local metadata
# management, file downloads, and data storage paths.
#
# Data source
# -----------
# Scryfall Bulk Data API
#
# Main responsibilities
# ---------------------
# 1. Manage paths for raw data and metadata
# 2. Load and save local dataset metadata
# 3. Retrieve available Scryfall bulk dataset information
# 4. Download dataset files
#
# Output
# ------
# Local raw dataset files and metadata used by the ingestion process.

# Import modules
import os
import json
import requests

from datetime import datetime
from pathlib import Path

# Base endpoint for Scryfall bulk data
BASE_URL = "https://api.scryfall.com/bulk-data"

HEADERS = {
    "User-Agent": "the-data-of-magic/1.0",
    "Accept": "application/json",
}

# Resolve current file path and identify the project root
CURRENT_FILE = Path(__file__).resolve()
PROJECT_ROOT = CURRENT_FILE.parents[1]

# Directory where raw data will be stored
DATA_DIR = PROJECT_ROOT / "data" / "raw"

# Directory where metadata will be stored
META_DIR = PROJECT_ROOT / "data" / "metadata"

# Path to metadata file used to track dataset versions
METADATA_PATH = META_DIR / "bulk_metadata.json"

# Ensure required directories exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
META_DIR.mkdir(parents=True, exist_ok=True)

# Metadata management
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

# Scryfall API
def fetch_bulk_data_info():
    """
    Fetch metadata about all available bulk datasets from Scryfall.

    Returns:
        list: List of dataset descriptors (type, size, updated_at, download_uri).
    """
    response = requests.get(
        BASE_URL,
        headers=HEADERS,
        timeout=30
    )
    response.raise_for_status()

    return response.json()["data"]

# File download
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

# Identify updates
def identify_updates(current_bulk_data, previous_metadata):
    """
    Identify new or updated datasets by comparing current and previous metadata.

    Args:
        current_bulk_data (list): Current Scryfall bulk dataset information.
        previous_metadata (dict): Metadata from the previous data download.

    Returns:
        list: Datasets that are new or have been updated.
    """

    datasets_to_update = []

    for dataset in current_bulk_data:
        dataset_type = dataset["type"]
        current_updated_at = dataset["updated_at"]

        previous_dataset = previous_metadata.get(dataset_type)

        if (
            previous_dataset is None
            or current_updated_at != previous_dataset["updated_at"]
        ):
            datasets_to_update.append(dataset)

    return datasets_to_update