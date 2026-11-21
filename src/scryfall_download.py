# 000 — Shaping the Vault
# Scryfall Bulk Data Downloader
#
# Purpose
# -------
# Download and maintain the local Scryfall bulk dataset used by the
# MTG Data Science project.
#
# Role in the project
# -------------------
# This script is the data ingestion entry point for Scryfall bulk data.
# It checks the locally stored dataset metadata against the current
# Scryfall metadata and downloads the dataset only when a new version
# is available.
#
# Data source
# -----------
# Scryfall Bulk Data API
#
# Workflow
# --------
# 1. Load previously stored metadata
# 2. Query Scryfall for available bulk datasets
# 3. Check the default_cards dataset for updates
# 4. Download the dataset when a new version is detected
# 5. Update the local metadata
#
# Output
# ------
# The current default_cards dataset and its associated metadata are
# stored in the project's data/raw directory.

# Import functions from modules
from pathlib import Path
from datetime import datetime

# Import utility functions and constants from scryfall_utils.py
from scryfall_utils import (
    load_previous_metadata,
    save_metadata,
    fetch_bulk_data_info,
    download_file,
    DATA_DIR
)


def main():
    """
    Main execution function of the downloader script.

    Workflow:
    1. Load previously stored metadata
    2. Query the Scryfall API for available bulk datasets
    3. Check whether the 'default_cards' dataset has been updated
    4. Download only the new or updated dataset
    5. Save updated metadata for future runs
    """

    # Load metadata from the previous run (if it exists)
    previous_metadata = load_previous_metadata()
    new_metadata = {}

    # Fetch the list of available bulk datasets from Scryfall
    bulk_data_list = fetch_bulk_data_info()

    print(f"📦 Found {len(bulk_data_list)} datasets")

    # Iterate over each dataset returned by the API
    for dataset in bulk_data_list:

        # Filter only for 'default_cards' dataset
        if dataset["type"] != "default_cards":
            continue

        # Extract relevant fields
        name = dataset["type"]             # will be 'default_cards'
        updated_at = dataset["updated_at"]
        download_url = dataset["download_uri"]
        file_size = dataset["size"]

        # Display basic information
        print(f"\n🔍 {name}")
        print(f"   Updated: {updated_at}")
        print(f"   Size: {file_size / (1024*1024):.2f} MB")

        # Retrieve previous version info (if any)
        prev_updated = previous_metadata.get(name, {}).get("updated_at")

        # Define path to save the file
        filepath = DATA_DIR / f"{name}.json"

        # Download only if there is a new version
        if prev_updated != updated_at:
            print("🆕 New version detected!")
            download_file(download_url, filepath)
        else:
            print("⏩ Already up to date")

        # Update metadata for this dataset
        new_metadata[name] = {
            "updated_at": updated_at,
            "size": file_size,
            "last_checked": datetime.utcnow().isoformat(),
            "local_path": str(filepath)
        }

    # Save updated metadata
    save_metadata(new_metadata)

    print("\n💾 Metadata updated")


if __name__ == "__main__":
    main()