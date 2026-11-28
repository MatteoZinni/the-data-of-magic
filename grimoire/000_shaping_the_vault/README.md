# 000 Shaping The Vault
Shaping the Vault establishes the data foundation for The Data of Magic project. Its purpose is to acquire, organize, inspect, and prepare the datasets provided by Scryfall, creating a reliable and reusable data repository for future studies. The workflow begins by retrieving the available bulk datasets and preserving their original compressed files. It then explores their structure, identifies relevant fields and relationships, and defines the necessary preparation and validation steps. The resulting processed datasets will serve as a consistent starting point for subsequent data exploration, analysis, and visualization projects. Rather than addressing specific research questions, this project focuses on building and maintaining the data infrastructure that supports the entire analytical workflow.

## Objectives
The main objectives of Shaping the Vault are:
- Acquisition: Retrieve the available bulk datasets from Scryfall.
- Preservation: Keep the original downloaded files as a reference and reusable data source.
- Organization: Organize the acquired datasets into a structured repository.
- Inspection: Explore dataset records, available fields, and corresponding Python data types.
- Comparison: Identify common fields, dataset-specific fields, and differences in data representation.
- Documentation: Record the characteristics and findings of the inspection process to support future data exploration and analysis.

## Data Source
The project uses the Bulk Data service provided by Scryfall, which makes large collections of Magic: The Gathering card data available for download. These datasets provide different representations and selections of card-related information, allowing users to choose the data source that best suits their needs. The original files are preserved to maintain a reference to the source data and allow subsequent projects to work from the same foundation.

## Workflow
The project follows a workflow divided into three main stages.

### 1. Data Acquisition
The first stage focuses on retrieving the bulk datasets provided by Scryfall. The acquisition process includes:
1. Accessing the available bulk data information.
2. Identifying the datasets relevant to the project.
3. Downloading the corresponding files.
4. Preserving the original compressed files.
This stage establishes the initial collection of source data used throughout the project.

### 2. Data Storage
After acquisition, the downloaded datasets are organized within the project's data directory. The storage process aims to maintain a clear distinction between the original downloaded files and their locally accessible contents, ensuring that the source data remains available for future use. Preserving the original files also makes it possible to repeat the inspection process or develop new workflows without having to retrieve the data again.

### 3. Data Inspection
The final stage explores the structure and content of the acquired datasets. The inspection process is divided into several steps:
1. **Dataset Records:** the first record of each dataset is examined to obtain an initial overview of its structure and the information it contains. Available Fields and Data Types
2. **Available Fields and Data Types:** the available fields and their corresponding Python data types are inspected to understand how information is organized within individual datasets.
3. **Compare Available Fields:** the fields available across datasets are compared to identify common attributes and dataset-specific information. 
4. **Compare Field Types Across Datasets:** the Python data types associated with corresponding fields are compared to identify differences in data representation across datasets.

Together, these steps provide a structured overview of the available information and highlight similarities and differences in dataset organization.

## Methods and Implementation
The Scryfall Bulk Data Utilities (`scryfall_utils.py`) module provides reusable functions for retrieving Scryfall bulk dataset information, managing local metadata, and downloading dataset files. The module defines the main project paths, separating raw dataset files from metadata. The data/raw directory is used to store downloaded files, while data/metadata contains the local metadata file, bulk_metadata.json. Both directories are automatically created if they do not already exist.
The metadata management functions support the tracking of dataset versions across successive executions:
- `load_previous_metadata()` reads the metadata saved during previous runs, returning an empty dictionary when no metadata file is available.
- `save_metadata(metadata)` stores the supplied metadata in JSON format, making it available for subsequent update checks.
The interaction with the Scryfall Bulk Data API is handled by fetch_bulk_data_info(), which retrieves the list of available bulk datasets and returns their metadata. This information includes attributes such as dataset type, size, update timestamp, and download URI. The module also provides two functions for managing dataset updates and downloads:
- `identify_updates` (`current_bulk_data`, `previous_metadata`) compares the current `updated_at` timestamps provided by Scryfall with those stored locally. It returns datasets that are new or whose recorded update timestamp has changed.
- `download_file(url, filepath)` downloads a dataset from the specified URL and saves it to the destination path.
These utilities provide the supporting functionality for the Scryfall data acquisition process. They are used by the Scryfall Bulk Data Downloader script, which coordinates the ingestion workflow by retrieving dataset information, checking for updates, downloading new versions, and maintaining the local metadata.

## Findings
1. **Dataset Overview:**: total of **seven datasets** were successfully acquired from Scryfall and preserved as compressed JSONL files. The downloaded files have a combined compressed size of 552.57 MB, with considerable differences in size across datasets. The `all_cards` dataset is by far the largest, accounting for approximately 70.4% of the total compressed size. `default_cards` is the second largest dataset, followed by `unique_artwork` and `oracle_cards`. By contrast, `art_tags`, `oracle_tags`, and `rulings` occupy considerably less storage space. These differences reflect the varying scope and content of the available datasets.

|     Dataset    | Compressed Size |
|:--------------:|----------------:|
| all_cards      |       389.20 MB |
| art_tags       |        12.84 MB |
| default_cards  |        77.52 MB |
| oracle_cards   |        24.36 MB |
| oracle_tags    |         5.84 MB |
| rulings        |         5.25 MB |
| unique_artwork |        37.56 MB |

2. **Dataset Structure:** the inspection of the first record of each dataset revealed differences in the number of available fields.
Three main structural groups can be identified:
- Card datasets: `all_cards`, `default_cards`, `oracle_cards`, `unique_artwork`, containing between 63 and 69 fields.
- Tag datasets: `art_tags` and `oracle_tags`, both containing 11 fields.
- Rulings dataset: a more compact structure consisting of 5 fields.

An important observation is that `all_cards`, `default_cards`, and `unique_artwork` share exactly the same 63 fields. The `oracle_cards` dataset contains 69 fields, including additional attributes such as `power`, `toughness`, `watermark`, `flavor_text`, `frame_effects`, `security_stamp`, `edhrec_rank`, and `preview`.This highlights the structural similarities between some datasets, as well as the additional information provided by others.

3. **Field Availability Across Datasets:** the comparison of available fields revealed which attributes are shared across datasets and which are specific to individual collections. The main observations include:
- Shared fields: several **card-related datasets** share a common set of attributes, particularly `all_cards`, `default_cards`, and `unique_artwork`, which contain identical field structures.
- Specialized fields: some attributes are available only in **specific datasets**. For example, `watermark` is exclusive to `oracle_cards` among the inspected datasets, while aliases is present in `art_tags` and `oracle_tags`.
- Different dataset scopes: `art_tags`, `oracle_tags`, and rulings have distinct field structures reflecting their specialized content.

The field availability comparison prov:ides an overview of the information covered by each dataset and helps identify which sources are suitable for different data exploration and analysis purposes.

4. **Field Data Types Across Datasets:** the comparison of Python data types provided additional insight into how information is represented across the datasets. The inspection also highlighted the presence of different data structures:
- Scalar values: types such as _str_, _int_, _float_, and _bool_ represent individual values.
- Lists: fields such as _colors_, _artist_ids_, and _all parts_ contain collections of elements.
- Dictionaries: fields such as _image uris_, _legalities_, and _prices_ store structured information as key-value mappings.

A difference was also identified in the description _field_ of the tag datasets: its type is _NoneType_ in the inspected `art_tags` record and _str_ in the inspected `oracle_tags` record. This illustrates that fields with the same name may not always have the same Python data type across datasets. It is important to note that this comparison is based on the first record of each dataset and therefore provides an initial overview rather than a complete validation of all records.

5. **Key Observations**: the overall inspection highlights several important characteristics of the Scryfall bulk datasets.
- Different dataset scopes: the **seven datasets** provide different collections and representations of _Magic: The Gathering information_.
- Shared structural foundations: some datasets, particularly `all_cards`, `default_cards`, and `unique_artwork`, share identical field structures.
- Specialized information: other datasets provide specific attributes and information according to their individual purposes.
Consistent data representation: **many shared fields** maintain consistent Python data types across the inspected datasets.
- Structured data values: the presence of **lists** and **dictionaries** shows that several attributes contain **collections** or **nested** information rather than simple scalar values.
Together, these findings provide a clearer understanding of the available Scryfall data, its organization, and its potential uses.
They also establish a useful reference for subsequent subprojects, which can select and process the datasets according to their specific requirements.