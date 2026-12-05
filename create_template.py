import pandas as pd
import json

# The 8 columns agreed upon
columns = ["id", "name", "category", "level", "benefits", "eligibility", "official_link", "state"]

# Start with the 6 we already have (optional, but good for consistency)
existing_data = [
    {"id": 1, "name": "PM-KISAN", "category": "Farmers", "level": "Central", "benefits": "Rs 6,000/year", "eligibility": "Landholding farmers", "official_link": "https://pmkisan.gov.in", "state": "Central"},
    {"id": 2, "name": "Ayushman Bharat PM-JAY", "category": "Health", "level": "Central", "benefits": "Rs 5 lakh cover", "eligibility": "SECC families", "official_link": "https://pmjay.gov.in", "state": "Central"},
    {"id": 3, "name": "Sukanya Samriddhi", "category": "Women", "level": "Central", "benefits": "High interest savings", "eligibility": "Girl child < 10 yrs", "official_link": "https://www.indiapost.gov.in", "state": "Central"},
    {"id": 4, "name": "Atal Pension Yojana", "category": "Pension", "level": "Central", "benefits": "Rs 1k-5k pension", "eligibility": "Age 18-40", "official_link": "https://www.npscra.nsdl.co.in", "state": "Central"},
    {"id": 5, "name": "PMAY-Gramin", "category": "Housing", "level": "Central", "benefits": "Housing assistance", "eligibility": "Rural poor", "official_link": "https://pmayg.nic.in", "state": "Central"},
    {"id": 6, "name": "Rythu Bandhu", "category": "Farmers", "level": "State", "benefits": "Rs 10k/acre", "eligibility": "Telangana farmers", "official_link": "https://rythubandhu.telangana.gov.in/", "state": "Telangana"}
]

# Create DataFrame from existing data
df = pd.DataFrame(existing_data, columns=columns)

# Save to Excel, putting blank rows for the rest
with pd.ExcelWriter("schemes_raw.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Schemes", index=False)

print("✅ Created schemes_raw.xlsx with 6 starting schemes.")
print("Open it, and add rows 7 to 30 manually.")