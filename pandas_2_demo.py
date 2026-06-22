import pandas as pd

print("pandas version:", pd.__version__)
print("Dataset: d:\\datascience\\data.csv")

# Read the existing dataset from the workspace
csv_path = "data.csv"

# Regular read_csv
df_default = pd.read_csv(csv_path)
print("\nDefault dtypes:")
print(df_default.dtypes)

# pandas 2.0-specific reading with nullable dtype backend
try:
    df_nullable = pd.read_csv(csv_path, dtype_backend="numpy_nullable")
    print("\nNullable backend dtypes (pandas 2.0+):")
    print(df_nullable.dtypes)
except TypeError:
    df_nullable = df_default.copy()
    print("\nThis pandas version does not support dtype_backend. Skipping dtype_backend example.")

# Convert dtypes using pandas 2.0 nullable dtype backend when available
try:
    df_converted = df_default.convert_dtypes(dtype_backend="numpy_nullable")
    print("\nConverted dtypes with convert_dtypes(dtype_backend='numpy_nullable'):")
    print(df_converted.dtypes)
except TypeError:
    df_converted = df_default.convert_dtypes()
    print("\nConverted dtypes with convert_dtypes():")
    print(df_converted.dtypes)

# Example operations that are useful for comparing pandas versions
print("\nData sample:")
print(df_default.head(5).to_string(index=False))

# Filtering rows with missing values in Type2, grouping, and aggregation
filtered = df_default.dropna(subset=["Type2"])
print("\nRows with Type2 present:", len(filtered))

grouped = df_default.groupby("Type1", dropna=False)["Weight"].mean().sort_values(ascending=False)
print("\nAverage weight by Type1:")
print(grouped)

# Query example: pandas 2.0 has stricter expression evaluation, but query still works
water_pokemon = df_default.query("Type1 == 'Water' or Type2 == 'Water'")
print("\nWater-type Pokemon:\n", water_pokemon["Name"].to_list())

# Nullable boolean example for legacy flag column if using pandas 2.0
if "Legendarid" in df_nullable.columns:
    df_nullable["is_legendary"] = df_nullable["Legendarid"].astype("boolean")
    print("\nNullable boolean sample:")
    print(df_nullable[["Name", "Legendarid", "is_legendary"]].head(5).to_string(index=False))
