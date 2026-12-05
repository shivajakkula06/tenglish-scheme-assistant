import pandas as pd

# All 30 schemes with verified details
data = [
    {"id": 1, "name": "PM-KISAN", "category": "Farmers", "level": "Central", "benefits": "Rs 6,000 per year in three installments", "eligibility": "Landholding farmer families", "official_link": "https://pmkisan.gov.in", "state": "Central"},
    {"id": 2, "name": "Ayushman Bharat PM-JAY", "category": "Health", "level": "Central", "benefits": "Health cover of Rs 5 lakh per family per year", "eligibility": "Families listed under SECC data", "official_link": "https://pmjay.gov.in", "state": "Central"},
    {"id": 3, "name": "Sukanya Samriddhi Yojana", "category": "Women", "level": "Central", "benefits": "Savings account for girl child with higher interest", "eligibility": "Girl child below 10 years of age", "official_link": "https://www.indiapost.gov.in", "state": "Central"},
    {"id": 4, "name": "Atal Pension Yojana", "category": "Pension", "level": "Central", "benefits": "Monthly pension of Rs 1,000 to Rs 5,000 after age 60", "eligibility": "Age 18 to 40 with a bank account", "official_link": "https://www.npscra.nsdl.co.in", "state": "Central"},
    {"id": 5, "name": "PMAY-Gramin", "category": "Housing", "level": "Central", "benefits": "Financial assistance to build a pucca house", "eligibility": "Eligible rural households without a pucca house", "official_link": "https://pmayg.nic.in", "state": "Central"},
    {"id": 6, "name": "Rythu Bandhu", "category": "Farmers", "level": "State", "benefits": "Rs 10,000 per acre per year to farmers", "eligibility": "Farmers owning agricultural land in Telangana", "official_link": "https://rythubandhu.telangana.gov.in/", "state": "Telangana"},
    {"id": 7, "name": "PM Fasal Bima Yojana", "category": "Farmers", "level": "Central", "benefits": "Affordable crop insurance with premiums from 1.5% to 5%", "eligibility": "All farmers growing notified crops", "official_link": "https://pmfby.gov.in", "state": "Central"},
    {"id": 8, "name": "Kisan Credit Card", "category": "Farmers", "level": "Central", "benefits": "Short-term credit up to Rs 5 lakh at subsidized interest", "eligibility": "Farmers and SHGs/JLGs", "official_link": "https://www.nabard.org", "state": "Central"},
    {"id": 9, "name": "Aarogyasri", "category": "Health", "level": "State", "benefits": "Free cashless treatment up to Rs 2 lakh per family", "eligibility": "BPL families in Telangana", "official_link": "https://aarogyasri.telangana.gov.in/", "state": "Telangana"},
    {"id": 10, "name": "PM Jan Aushadhi", "category": "Health", "level": "Central", "benefits": "Quality generic medicines at 50%-80% cheaper prices", "eligibility": "Open to all citizens", "official_link": "https://janaushadhi.gov.in", "state": "Central"},
    {"id": 11, "name": "Beti Bachao Beti Padhao", "category": "Women", "level": "Central", "benefits": "Awareness program for survival and education of girl child", "eligibility": "Targets young couples and communities", "official_link": "https://wcd.gov.in", "state": "Central"},
    {"id": 12, "name": "Mahila Shakti Kendra", "category": "Women", "level": "Central", "benefits": "Community engagement for women empowerment", "eligibility": "Targets women in rural areas", "official_link": "https://wcd.gov.in", "state": "Central"},
    {"id": 13, "name": "Indira Gandhi Old Age Pension", "category": "Pension", "level": "Central", "benefits": "Monthly pension for old-aged persons", "eligibility": "BPL persons aged 60 years and above", "official_link": "https://nsap.nic.in", "state": "Central"},
    {"id": 14, "name": "PMAY-Urban", "category": "Housing", "level": "Central", "benefits": "Central assistance for affordable housing in urban areas", "eligibility": "EWS/LIG/MIG categories", "official_link": "https://pmay-urban.gov.in", "state": "Central"},
    {"id": 15, "name": "MGNREGA", "category": "Employment", "level": "Central", "benefits": "Guarantees 100 days of unskilled manual wage employment", "eligibility": "Adult members of rural households", "official_link": "https://nrega.nic.in", "state": "Central"},
    {"id": 16, "name": "PM Rozgar Protsahan", "category": "Employment", "level": "Central", "benefits": "Government pays employer contribution for new employees", "eligibility": "New employees with salary up to Rs 15,000/month", "official_link": "https://www.epfindia.gov.in", "state": "Central"},
    {"id": 17, "name": "Mudra Loan (PMMY)", "category": "Business", "level": "Central", "benefits": "Collateral-free loans up to Rs 10 lakh for micro enterprises", "eligibility": "Indian citizens with a business plan", "official_link": "https://www.mudra.org.in", "state": "Central"},
    {"id": 18, "name": "Stand-Up India", "category": "Business", "level": "Central", "benefits": "Bank loans between Rs 10 lakh and Rs 1 crore", "eligibility": "SC/ST and/or women entrepreneurs", "official_link": "https://www.standupmitra.in", "state": "Central"},
    {"id": 19, "name": "Ujjwala Yojana", "category": "Welfare", "level": "Central", "benefits": "Free LPG connection with financial assistance", "eligibility": "Adult women from BPL households", "official_link": "https://www.pmuy.gov.in", "state": "Central"},
    {"id": 20, "name": "PM Poshan (Mid-Day Meal)", "category": "Education", "level": "Central", "benefits": "Hot cooked meals to children in government schools", "eligibility": "Children in Classes I to VIII", "official_link": "https://pmposhan.education.gov.in", "state": "Central"},
    {"id": 21, "name": "Post-Matric Scholarship", "category": "Education", "level": "Central", "benefits": "Financial assistance covering tuition fees and allowances", "eligibility": "SC/ST/OBC/Minority students studying post-matric", "official_link": "https://scholarships.gov.in", "state": "Central"},
    {"id": 22, "name": "National Means-cum-Merit", "category": "Education", "level": "Central", "benefits": "Scholarship of Rs 12,000 per annum", "eligibility": "Class IX students with parental income below limit", "official_link": "https://scholarships.gov.in", "state": "Central"},
    {"id": 23, "name": "NSAP (National Social Assistance)", "category": "Welfare", "level": "Central", "benefits": "Umbrella scheme providing pensions and family benefits", "eligibility": "BPL persons/families", "official_link": "https://nsap.nic.in", "state": "Central"},
    {"id": 24, "name": "PM Kaushal Vikas (Skill India)", "category": "Employment", "level": "Central", "benefits": "Short-term skill training and certification", "eligibility": "Indian youth looking for skill training", "official_link": "https://www.pmkvyofficial.org", "state": "Central"},
    {"id": 25, "name": "Ayushman Arogya Mandir", "category": "Health", "level": "Central", "benefits": "Comprehensive primary healthcare services", "eligibility": "All citizens", "official_link": "https://ab-hwc.nhp.gov.in", "state": "Central"},
    {"id": 26, "name": "PM SVANidhi", "category": "Business", "level": "Central", "benefits": "Working capital loan up to Rs 50,000 for street vendors", "eligibility": "Street vendors in urban areas", "official_link": "https://pmsvanidhi.mohua.gov.in", "state": "Central"},
    {"id": 27, "name": "PM Vishwakarma", "category": "Business", "level": "Central", "benefits": "Collateral-free credit support up to Rs 3 lakh", "eligibility": "Traditional artisans and craftspeople", "official_link": "https://pmvishwakarma.gov.in", "state": "Central"},
    {"id": 28, "name": "Rashtriya Vayoshri Yojana", "category": "Welfare", "level": "Central", "benefits": "Free physical aids and assisted-living devices for senior citizens", "eligibility": "Senior citizens belonging to BPL category", "official_link": "https://www.socialjustice.nic.in", "state": "Central"},
    {"id": 29, "name": "PM Kisan Maandhan Yojana", "category": "Pension", "level": "Central", "benefits": "Assured monthly pension of Rs 3,000 after age 60", "eligibility": "Small and marginal farmers aged 18 to 40", "official_link": "https://maandhan.in", "state": "Central"},
    {"id": 30, "name": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana", "category": "Employment", "level": "Central", "benefits": "Placement-linked skill development training for rural poor youth", "eligibility": "Rural poor youth aged 15 to 35 years", "official_link": "https://ddugky.gov.in", "state": "Central"}
]

# Create DataFrame
df = pd.DataFrame(data)

# Save to Excel
df.to_excel("schemes_raw.xlsx", index=False)

print("✅ Successfully generated schemes_raw.xlsx with 30 schemes!")
print("Open the file to verify.")