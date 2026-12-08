import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data from your database
import sqlite3
conn = sqlite3.connect("schemes.db")

# We use pandas to read directly from SQL! (Very common in DA jobs)
df = pd.read_sql_query("SELECT * FROM schemes", conn)
conn.close()

# Set a clean visual style
plt.style.use('ggplot')

# --- CHART 1: Schemes per Category ---
plt.figure(figsize=(10, 5))
category_counts = df['category'].value_counts()
category_counts.plot(kind='bar', color='skyblue', edgecolor='black')

plt.title('Number of Schemes per Category', fontsize=14)
plt.xlabel('Category', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('chart1_category.png')  # Saves the image to your folder
print("✅ Saved chart1_category.png")

# --- CHART 2: Central vs State Schemes ---
plt.figure(figsize=(6, 6))
level_counts = df['level'].value_counts()
level_counts.plot(kind='pie', autopct='%1.1f%%', colors=['#66b3ff','#99ff99'], startangle=90)

plt.title('Central vs State Schemes', fontsize=14)
plt.ylabel('') # Hide the default y-label for pie charts
plt.tight_layout()
plt.savefig('chart2_level.png')
print("✅ Saved chart2_level.png")

# --- CHART 3: Telangana Schemes Breakdown ---
# Filter only Telangana schemes
telangana_df = df[df['state'] == 'Telangana']

plt.figure(figsize=(8, 4))
# Let's just show their names as a horizontal bar chart
plt.barh(telangana_df['name'], telangana_df['id'], color='lightcoral', edgecolor='black')

plt.title('Telangana Specific Schemes (by ID)', fontsize=14)
plt.xlabel('Scheme ID', fontsize=12)
plt.ylabel('Scheme Name', fontsize=12)
plt.tight_layout()
plt.savefig('chart3_telangana.png')
print("✅ Saved chart3_telangana.png")

print("\nAll charts generated successfully!")