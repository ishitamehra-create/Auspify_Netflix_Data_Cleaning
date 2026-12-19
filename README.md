# Netflix Data Cleaning & Preparation

**Auspify Technologies | Data Analysis Using Python Internship**

---

## Project Overview

Reliable data analysis begins with reliable data. This project focuses on transforming the raw Netflix Movies and TV Shows dataset into a structured, consistent, and analysis-ready dataset using Python and Pandas.

The primary objective is to assess the quality of the source data, identify inconsistencies, apply appropriate cleaning techniques, and validate the resulting dataset while preserving the original records.

This project demonstrates a practical data preparation workflow commonly used in data analytics projects.

## Project Objectives

- Examine the structure and quality of the raw dataset.
- Identify missing values, placeholder entries, and formatting inconsistencies.
- Detect and handle duplicate records.
- Standardize categorical information and text formatting.
- Convert date information into an appropriate datetime data type.
- Export and validate a separate cleaned dataset.

## Dataset Overview

| Attribute | Details |
|---|---|
| Dataset | Netflix Movies and TV Shows |
| Source file | Dataset.csv |
| Initial records | 8,790 |
| Columns | 10 |
| File format | CSV |
| Final records | 8,790 |

### Data Dictionary

| Column | Description |
|---|---|
| `show_id` | Unique identifier for each title |
| `type` | Content type: Movie or TV Show |
| `title` | Name of the movie or TV show |
| `director` | Director associated with the title |
| `country` | Country associated with the content |
| `date_added` | Date the title was added to Netflix |
| `release_year` | Original release year |
| `rating` | Content maturity classification |
| `duration` | Movie duration or number of TV show seasons |
| `listed_in` | Genre and category information |

## Technology Stack

- **Python** – Core programming language
- **Pandas** – Data inspection, transformation, and cleaning
- **Visual Studio Code** – Development environment
- **CSV** – Source and processed data format

## Data Cleaning Methodology

The project follows a structured data preparation workflow:

**1. Data Loading and Initial Assessment**

- Imported the source CSV using Pandas.
- Examined the first records and dataset dimensions.
- Reviewed column names and data types using DataFrame inspection.

**2. Data Quality Assessment**

- Checked null values across all columns.
- Identified empty string values.
- Inspected exact duplicate records.
- Identified placeholder entries such as `Not Given`.
- Detected leading and trailing whitespace inconsistencies.

**3. Data Transformation**

- Removed unnecessary leading and trailing whitespace from text fields.
- Converted `Not Given` placeholders into missing-value representations.
- Standardized content type labels as `Movie` and `TV Show`.
- Normalized rating text formatting.
- Converted `date_added` into a datetime data type.

**4. Data Integrity and Export**

- Removed exact duplicate rows where present.
- Preserved records containing unavailable director or country information.
- Exported the processed dataset separately from the original source file.
- Reloaded the exported CSV to verify the final output.

## Data Quality Assessment Results

The initial inspection identified the following:

| Quality Check | Finding |
|---|---:|
| Total records | 8,790 |
| Total columns | 10 |
| Actual null values before cleaning | 0 |
| Empty string values | 0 |
| Exact duplicate rows | 0 |
| `Not Given` in Director | 2,588 |
| `Not Given` in Country | 287 |
| Titles with whitespace inconsistency | 1 |

### Treatment of Missing Information

Although the initial dataset contained no actual null values, some fields used the text placeholder `Not Given`.

These entries were converted into proper missing-value representations rather than deleting the associated records.

This approach preserves the available information and avoids unnecessary record loss.

## Final Validation Results

The exported dataset was reloaded and checked to confirm the transformations.

| Validation Metric | Final Result |
|---|---:|
| Final dataset dimensions | 8,790 × 10 |
| Duplicate records | 0 |
| Movie records | 6,126 |
| TV Show records | 2,664 |
| Missing Director values | 2,588 |
| Missing Country values | 287 |
| Date column data type | datetime |

**Data integrity:** All 8,790 records were retained, and the exported dataset passed the duplicate-record validation check.

## Project Directory Structure

```text
Task_1_Netflix_Cleaning/
│
├── data/
│   ├── raw/
│   │   └── Dataset.csv
│   │
│   └── processed/
│       └── netflix_cleaned.csv
│
├── clean_netflix.py
├── requirements.txt
└── README.md
```

## Installation and Execution

**Prerequisites:** Python 3.x and pip.

**1. Clone the repository**

```bash
git clone https://github.com/ishitamehra-create/Auspify_Netflix_Data_Cleaning
```

**2. Navigate to the project directory**

```bash
cd Task_1_Netflix_Cleaning
```

**3. Install the required dependency**

```bash
pip install -r requirements.txt
```

**4. Execute the cleaning script**

```bash
python clean_netflix.py
```

**5. Access the output**

The processed dataset will be available at:

`data/processed/netflix_cleaned.csv`

## Key Takeaways

This project provided practical experience in:

- Data quality assessment and profiling.
- Missing-value identification and treatment.
- Text normalization and categorical standardization.
- Duplicate detection and data integrity checks.
- Datetime conversion using Pandas.
- Exporting and validating processed datasets.

## Conclusion

The Netflix dataset was successfully processed through a structured data cleaning and validation workflow.

The resulting dataset preserves the complete set of 8,790 records while addressing identified placeholder values, text formatting issues, categorical consistency, and date representation.

The project establishes a clean foundation for subsequent exploratory data analysis, visualization, and data-driven insights.

---

**Project developed as part of the Data Analysis Using Python Internship at Auspify Technologies.**