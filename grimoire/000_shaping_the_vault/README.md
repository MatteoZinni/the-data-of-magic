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

Accessing the available bulk data information.
Identifying the datasets relevant to the project.
Downloading the corresponding files.
Preserving the original compressed files.
This stage establishes the initial collection of source data used throughout the project.

### 2. Data Storage
After acquisition, the downloaded datasets are organized within the project's data directory. The storage process aims to maintain a clear distinction between the original downloaded files and their locally accessible contents, ensuring that the source data remains available for future use. Preserving the original files also makes it possible to repeat the inspection process or develop new workflows without having to retrieve the data again.

### 3. Data Inspection
The final stage explores the structure and content of the acquired datasets. The inspection process is divided into several steps:

1. Dataset Records: The first record of each dataset is examined to obtain an initial overview of its structure and the information it contains. Available Fields and Data Types
2. Available Fields and Data Types: The available fields and their corresponding Python data types are inspected to understand how information is organized within individual datasets.
3. Compare Available Fields: the fields available across datasets are compared to identify common attributes and dataset-specific information. 
4. Compare Field Types Across Datasets he Python data types associated with corresponding fields are compared to identify differences in data representation across datasets.

Together, these steps provide a structured overview of the available information and highlight similarities and differences in dataset organization.

## Findings