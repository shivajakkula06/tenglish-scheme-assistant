"""
DAY 1 - Python basics for data (Shiva)

Sample data in schemes_sample.json is for PRACTICE ONLY.
Verify every detail on the official site before using it in the real dataset.

Exercises (write your code under each TODO):
 1. Load schemes_sample.json and print how many schemes there are.
 2. Print the name and category of every scheme, one per line.
 3. Print only the schemes whose category is "Health" or "Pension".
 4. Make a list of all scheme names and print it.
 5. Write a function find_scheme(schemes, word) that returns the schemes whose
    name contains `word` (ignore upper/lower case). Test it with "pm".
 6. Add a new scheme of your own (dict) to the list, then save the full list
    to a new file called my_schemes.json.
"""
import json

# 1. Load the file
with open("schemes_sample.json", encoding="utf-8") as f:
    schemes = json.load(f)

# TODO 1: print the count
# TODO 1: print the count
print(len(schemes))
print("-----")
# TODO 2: loop and print name + category
for s in schemes:
    print(s["name"], "-", s["category"])
print("-----")
# TODO 3: filter Health / Pension
for s in schemes:
    if s["category"] in ["Health","Pension"]:
        print(s["name"], "-", s["category"])
print("-----")
# TODO 4: list of names
names=[s["name"] for s in schemes]
print(names)
print("-----")

# TODO 5: write find_scheme(schemes, word) here
def find_scheme(schemes,word):
    result=[]
    for s in schemes:
        if word.lower() in s["name"].lower():
            result.append(s)
    return result
print(find_scheme(schemes,"pension"))
print(find_scheme(schemes,"yojana"))
print("-----")

# TODO 6: add your own scheme and save to my_schemes.json
# (use ensure_ascii=False and indent=2 in json.dump so Telugu text stays readable)
new_scheme = {
    "id": 6,
    "name": "Rythu Bandhu",
    "category": "Farmers",
    "level": "State",
    "benefits": "Rs 10,000 per acre per year to farmers",
    "eligibility": "Farmers owning agricultural land in Telangana",
    "official_link": "https://rythubandhu.telangana.gov.in/"
}
schemes.append(new_scheme)
with open("my_schemes.json","w",encoding="utf-8") as f:
    json.dump(schemes,f,ensure_ascii=False,indent=2)
print("Saved",len(schemes),"schemes to my_schemes.json")

print("JAI SREERAM")