import sqlite3

# Connect to the database
conn = sqlite3.connect("schemes.db")
cursor = conn.cursor()

def run_query(title, sql):
    print(f"\n--- {title} ---")
    cursor.execute(sql)
    results = cursor.fetchall()
    for row in results:
        print(row)
    print("-" * 30)

# Query 1: Get all schemes (just names)
run_query("All Scheme Names", "SELECT name FROM schemes;")

# Query 2: Filter by category (Health)
run_query("Health Schemes", "SELECT name, benefits FROM schemes WHERE category = 'Health';")

# Query 3: Filter by State (Telangana)
run_query("Telangana Schemes", "SELECT name, level FROM schemes WHERE state = 'Telangana';")

# Query 4: Count total schemes
run_query("Total Schemes Count", "SELECT COUNT(*) FROM schemes;")

# Query 5: Group by category (like pandas value_counts)
run_query("Schemes per Category", "SELECT category, COUNT(*) as count FROM schemes GROUP BY category;")

# Query 6: Filter with AND (Central AND Farmers)
run_query("Central Farmer Schemes", "SELECT name FROM schemes WHERE level = 'Central' AND category = 'Farmers';")

# Query 7: Search text (LIKE)
run_query("Schemes with 'Yojana'", "SELECT name FROM schemes WHERE name LIKE '%Yojana%';")

# Query 8: Sort alphabetically (ORDER BY)
run_query("Schemes A-Z", "SELECT name FROM schemes ORDER BY name ASC;")

# Query 9: Top 3 schemes by ID (LIMIT)
run_query("First 3 Schemes", "SELECT id, name FROM schemes ORDER BY id ASC LIMIT 3;")

# Query 10: Unique categories (DISTINCT)
run_query("Unique Categories", "SELECT DISTINCT category FROM schemes;")

conn.close()