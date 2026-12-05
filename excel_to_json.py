import pandas as pd
import json

# 1. Read the Excel file we just created
df = pd.read_excel("schemes_raw.xlsx")

# 2. Convert the DataFrame into a list of dictionaries (our JSON format)
schemes_list = df.to_dict(orient="records")

# 3. Save it as a clean JSON file
with open("schemes.json", "w", encoding="utf-8") as f:
    json.dump(schemes_list, f, ensure_ascii=False, indent=2)

print(f"✅ Successfully converted {len(schemes_list)} schemes to schemes.json")