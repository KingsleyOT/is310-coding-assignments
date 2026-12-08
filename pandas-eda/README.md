# Exploring and Visualizing Culture

## Project Overview

This project explores gender representation among governors over time using the Gubernatorial Biographies dataset from Responsible Datasets in Context.

## Dataset

The dataset contains 2,486 records and 18 columns, including information about gender, race, political party, education, and years in office.

Source: https://www.responsible-datasets-in-context.com/posts/gubernatorial-bios/

## Analysis and Visualization

I used Pandas to load the dataset, examine its structure, count gender categories, and identify missing values. I used Altair to create an interactive bar chart showing gender representation across decades.

The visualization shows that men dominate the historical records, although female representation becomes more noticeable in recent decades. The dataset also contains missing information, particularly about education. These limitations are important when interpreting historical data.

## Files

- `governor_gender_analysis.ipynb` - Jupyter Notebook containing the analysis and visualization.
- `gubernatorial_bios_final.csv` - Dataset used for the analysis.
- `README.md` - Project description and instructions.

## How to Run

Install the required libraries:

```bash
pip install pandas altair notebook
```

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open `governor_gender_analysis.ipynb` and run all cells.

## AI Assistance

ChatGPT was used to assist with writing Python code, creating the visualization, and organizing the documentation.