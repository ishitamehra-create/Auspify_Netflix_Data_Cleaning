
import pandas as pd

# ==========================================
# AUSPIFY TECHNOLOGIES
# Task 1: Netflix Data Cleaning
# Step 3: Data Cleaning and Preparation
# ==========================================

# Load original dataset
input_path = "data/raw/Dataset.csv"
output_path = "data/processed/netflix_cleaned.csv"

df = pd.read_csv(input_path)

# Keep original dataset unchanged
cleaned_df = df.copy()

print("\n========== DATA CLEANING STARTED ==========")

# 1. Remove extra whitespace from text columns
text_columns = cleaned_df.select_dtypes(include="str").columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].str.strip()

# 2. Replace placeholder values with missing values
cleaned_df.replace("Not Given", pd.NA, inplace=True)

# 3. Standardize Type column
cleaned_df["type"] = (
    cleaned_df["type"]
    .str.strip()
    .str.casefold()
    .map({
        "movie": "Movie",
        "tv show": "TV Show"
    })
)

# 4. Standardize Rating column
cleaned_df["rating"] = (
    cleaned_df["rating"]
    .str.strip()
    .str.upper()
)

# 5. Convert date_added into datetime format
cleaned_df["date_added"] = pd.to_datetime(
    cleaned_df["date_added"],
    format="mixed",
    errors="coerce"
)

# 6. Remove exact duplicate rows if any
cleaned_df.drop_duplicates(inplace=True)

# 7. Export cleaned dataset
cleaned_df.to_csv(output_path, index=False)

# ==========================================
# CLEANING SUMMARY
# ==========================================

print("\n========== CLEANING SUMMARY ==========")

print("Original rows:", df.shape[0])
print("Cleaned rows:", cleaned_df.shape[0])

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

print("\nUpdated data types:")
print(cleaned_df.dtypes)

print("\nCleaned dataset saved successfully at:")
print(output_path)

print("\n========== DATA CLEANING COMPLETED ==========")


# ==========================================
# STEP 4: FINAL DATA VALIDATION
# ==========================================

print("\n========== FINAL DATA VALIDATION ==========")

# Reload exported cleaned dataset
final_df = pd.read_csv(
    "data/processed/netflix_cleaned.csv"
)

print("\n1. FINAL DATASET SHAPE")
print(final_df.shape)

print("\n2. DUPLICATE RECORDS")
print(final_df.duplicated().sum())

print("\n3. MISSING VALUES")
print(final_df.isnull().sum())

print("\n4. TYPE VALUES")
print(final_df["type"].value_counts())

print("\n5. RATING VALUES")
print(final_df["rating"].value_counts().head(10))

print("\n6. SAMPLE CLEANED RECORDS")
print(final_df.head())

print("\n========== VALIDATION COMPLETED ==========")
