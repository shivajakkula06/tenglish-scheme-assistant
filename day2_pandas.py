import pandas as pd

# Load Day 1 JSON data into a DataFrame (table: rows = schemes, cols = fields)
df = pd.read_json("my_schemes.json")

print("--- TODO 0: first look ---")
print(df.head())              # first 5 rows
print(df.shape)               # (rows, columns) -> (6, 7)
print(df.columns.tolist())    # column names as a plain list
print("---")

# TODO 1: row and column count
print("Rows: ", df.shape[0])
print("Columns: ", df.shape[1])

# TODO 2: filter rows where category is Health (boolean filtering)
health = df[df["category"] == "Health"]
print(health)

print("-----")

# TODO 3: filter Central-level schemes, show only name + level columns
central = df[df["level"] == "Central"]
print(central[["name", "level"]])

print("-----")

# TODO 4: count schemes per category (first EDA result)
print(df["category"].value_counts())

print("-----")
print(df.columns.tolist())

print("-----")

# TODO 5: add a new "state" column; default Central, override Rythu Bandhu
df["state"] = "Central"                                      # fill all rows
df.loc[df["name"] == "Rythu Bandhu", "state"] = "Telangana"  # update one row
print(df[["name", "level", "state"]])

print("-----")

# TODO 6: save cleaned data to CSV (index=False -> no row numbers as a column)
df.to_csv("schemes.csv", index=False)
print("Saved schemes.csv")


print("-----")
print(df.isnull().sum())
print(df.dtypes)