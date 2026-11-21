# The Data of Magic
## A data-driven exploration of Magic: The Gathering.

The Data of Magic is a Python-based project focused on collecting, organizing, processing, and exploring data related to Magic: The Gathering. The project aims to build a structured and reusable data repository, using publicly available data sources and developing tools and workflows for data analysis. Designed as a modular ecosystem of interconnected subprojects, The Data of Magic brings together different areas of data exploration and analysis. Each subproject addresses specific objectives while sharing common data sources, infrastructure, and reusable tools. At its foundation lies **Shaping the Vault**, the first project dedicated to building and maintaining the shared data foundation that will support the entire ecosystem.

## Projects

- [000 — Shaping the Vault](grimoire/000_shaping_the_vault/README.md)
- [001 — Shaping the Vault](grimoire/001_shaping_the_vault/README.md)

## 000 — Shaping the Vault
Shaping the Vault establishes the data foundation for The Data of Magic project. Its purpose is to acquire, organize, inspect, and prepare the datasets provided by Scryfall, creating a reliable and reusable data repository for future studies. The workflow begins by retrieving the available bulk datasets and preserving their original compressed files. It then explores their structure, identifies relevant fields and relationships, and defines the necessary preparation and validation steps. The resulting processed datasets will serve as a consistent starting point for subsequent data exploration, analysis, and visualization projects. Rather than addressing specific research questions, this project focuses on building and maintaining the data infrastructure that supports the entire analytical workflow.