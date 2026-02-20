from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# load the raw data

def load_2022():
	path = RAW_DIR / "records_2022.csv"
	df = pd.read_csv(path)
	print("Loaded 2022:", df.shape)
	return df

def load_2023():
	path = RAW_DIR / "records_2023.csv"
	df = pd.read_csv(path)
	print("Loaded 2023:", df.shape)
	return df


# standard shema 

STANDARD_COLUMNS = [
	"record_id",
	"date",
	"category",
	"value",
	"unit",
	"source",
	"status",
	"department",
	"priority",
]


# handling schema drift

def harmonize_schema(df_2022, df_2023):

	print("harmonizing shema ...")

	# Rename column in df_2023
	if "source_system" in df_2023.columns:
		df_2023 = df_2023.rename(columns={"source_system": "source"})

	# Add missing columns to df_2022
	df_2022["department"] = None
	df_2022["priority"] = None

	# Ensure both df have all columns
	df_2022 = df_2022[STANDARD_COLUMNS]
	df_2023 = df_2023[STANDARD_COLUMNS]

	# Combine the two datasets
	df = pd.concat([df_2022, df_2023], ignore_index=True)

	print("Combined dataset:", df.shape)
	return df


# cleaning the data

def clean_data(df):

	print(" ----------------- Starting cleaning process...")

	initial_rows = df.shape[0]

	# ------------------------ convert types 

	# Convert date
	df["date"] = pd.to_datetime(df["date"], errors="coerce")

	# Convert numeric value
	df["value"] = pd.to_numeric(df["value"], errors="coerce")

	# Strip whitespace from strings
	string_cols = ["category", "unit", "source", "status", "department", "priority"]

	for col in string_cols:
		df[col] = df[col].astype("string").str.strip()

	# ------------------------- normalize category strings

	# all lower case,
	# eliminating white space from beginning and end of the row, 
	# transform in one singel whitespace all the whitespace 
	# transform the - in _ 
	df["category"] = (
		df["category"]
		.str.lower()
		.str.strip()
		.str.replace(r"\s+", " ", regex=True)
		.str.replace("-", "_", regex=False)
	)
	
	#check if there are inconsistencies in category column values
	print("Unique category values:")
	print(df["category"].value_counts())
	
	#there are -> we make a category map
	category_map = {
		"labtest": "lab_test",
		"lab test": "lab_test",
	}
	df["category"] = df["category"].replace(category_map)
	
	print("Unique category values after maping:")
	print(df["category"].value_counts())

	# --------------------------- handlingg missing values 

	# Drop rows with missing record_id
	df = df.dropna(subset=["record_id"])

    # Drop rows with invalid or missing dates
	df = df.dropna(subset=["date"])

	# Remove negative values from value column
	df = df[df["value"] >= 0]

    # Replace missing category with "unknown"
	df["category"] = df["category"].fillna("unknown")

	# ----------------------------- remove duplicates

	before = df.shape[0]
	df = df.drop_duplicates(subset="record_id", keep="first")
	after = df.shape[0]

	print(f"\n Removed {before - after} duplicate records \n")

	# validation 
	if not df["record_id"].is_unique:
		raise ValueError("record_id is not unique after cleaning!")
	
	final_rows = df.shape[0]

	print("nr of rows before clining:", initial_rows)
	print("nr of rows after cleaning:", final_rows)
	print("total rows removed: ", initial_rows - final_rows)

	print ("\n am GATAAAAAAAAAAAAAAAAAAAAAAAT \n")

	print("Final dataset shape:", df.shape)

	print("-------------------------------------------- Finish cleaning process")
	return df

def save_outputs(df):

    csv_path = PROCESSED_DIR / "cleaned_data.csv"
    parquet_path = PROCESSED_DIR / "cleaned_data.parquet"

    df.to_csv(csv_path, index=False)
    df.to_parquet(parquet_path, index=False)

    print("Saved cleaned CSV and Parquet")

def main():
	print("Starting cleaning pipeline...")

	df_2022 = load_2022()
	df_2023 = load_2023()

	df = harmonize_schema(df_2022, df_2023)

	df = clean_data(df)

	save_outputs(df)

	print("Cleaning complete.")


if __name__ == "__main__":
	main()