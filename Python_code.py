import spacy
from collections import Counter

nlp = spacy.load("en_core_web_sm")

with open("Big_Projects/Big_Projects/Resume_ Analyzer/resume.txt", "r") as file:
  text = file.read()

doc = nlp(text)


people = []
organizations = []
skills = ["Python", "SQL", "Pandas", "Excel", "Power BI", "Git", "Machine Learning", "Natural Language Processing"]
found_skills = []
years = []

for token in doc:
 if token.text in skills:
    found_skills.append(token)

for ent in doc.ents:
  if ent.label_ == "PERSON":
    people.append(ent)
  elif ent.label_ == "ORG":
    organizations.append(ent)
  elif ent.label_ == "DATE":
    years.append(ent)


print(f"\nCandidate Name:")
for person in people:
  print(f" {person}")

print(f"\nOrganizations:")
for org in organizations:
  print(f" {org}")

print(f"\nSkills:")
for found_skill in found_skills:
  print(f" {found_skill}")

print(f"\nYears Mentioned:")
for year in years:
  print(f" {year}")


words = []
for token in doc:
  if not token.is_stop and not token.is_punct and not token.is_space and not token.like_num and not token.like_email:
    words.append(token)
common_words = Counter(words).most_common(7)
print(f"\nMost common Words:")
for word, count in common_words:
 print(f" {word}")