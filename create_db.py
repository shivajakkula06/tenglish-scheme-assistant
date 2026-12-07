import sqlite3
import json
conn=sqlite3.connect("schemes.db")
cursor=conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS schemes(
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    level TEXT,
    benefits TEXT,
    eligibility TEXT,
    official_link TEXT,
    state TEXT
)
""")

with open("schemes.json","r",encoding="utf-8") as f:
    schemes=json.load(f)

for s in schemes:
    cursor.execute("""
    insert or replace into schemes (id,name,category,level,benefits,eligibility,official_link,state)
    values (?,?,?,?,?,?,?,?)
""",(
s.get("id"),
s.get("name"),  
s.get("category"),
s.get("level"),
s.get("benefits"),
s.get("eligibility"),
s.get("official_link"),
s.get("state")
)
)

conn.commit()
print(f"✅ Successfully loaded {len(schemes)} schemes into schemes.db")
