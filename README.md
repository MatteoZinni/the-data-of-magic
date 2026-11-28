# The Data of Magic
## A data-driven exploration of Magic: The Gathering.

The Data of Magic is a Python-based project focused on collecting, organizing, processing, and exploring data related to Magic: The Gathering. The project aims to build a structured and reusable data repository, using publicly available data sources and developing tools and workflows for data analysis. Designed as a modular ecosystem of interconnected subprojects, The Data of Magic brings together different areas of data exploration and analysis. Each subproject addresses specific objectives while sharing common data sources, infrastructure, and reusable tools. At its foundation lies **Shaping the Vault**, the first project dedicated to building and maintaining the shared data foundation that will support the entire ecosystem.

## Projects

- [000 - Shaping the Vault](grimoire/000_shaping_the_vault/README.md)
- [001 - Shaping the Vault](grimoire/001_shaping_the_vault/README.md)

## 000 - Shaping the Vault

**Purpose**
Establishes the data foundation of **The Data of Magic** by collecting and preparing the datasets provided by Scryfall. This section focuses on building a reliable and reusable data repository that supports all subsequent analytical projects.

**Project scope**
This section addresses **data acquisition** and infrastructure rather than specific research questions. Its outputs provide the starting point for the analytical projects developed throughout the repository.

**Objectives**
- Retrieve and preserve Scryfall's original bulk datasets.
- Explore dataset structures, fields, and relationships.
- Identify the information relevant to future analyses.
- Define data preparation, cleaning, and validation procedures.
- Organize the resulting datasets into a consistent and reusable repository.

**Key Findings and Outcomes**
**Seven datasets** were successfully retrieved and preserved locally as compressed JSONL files, with a combined compressed size of approximately **552.57 MB**. These datasets cover different aspects of Magic: The Gathering data, including card information, artwork, tags, and rulings. The initial inspection revealed distinct structural characteristics across the datasets:
- Card datasets (`all_cards`, `default_cards`, `oracle_cards`, and `unique_artwork`) contain between **63 and 69 fields**, with substantial overlap in their structures.
- Tag datasets (`art_tags` and `oracle_tags`) share a more compact structure of **11 fields**.
- Rulings provide a specialized structure consisting of **5 fields**.

The comparison also highlighted differences in field availability and data representation. While several datasets share common attributes, others contain **specialized fields** reflecting their individual scope. The inspected records include scalar values, lists, and dictionaries, demonstrating the presence of both simple and nested data structures. These findings provide an initial overview of the organization, structure, and characteristics of Scryfall's Bulk Data collections. They establish a reference for selecting and processing datasets in subsequent subprojects, supporting the development of a structured and reusable The Data of Magic repository.