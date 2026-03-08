
import json

def load_skills(path="data/ontology/skills_ontology.json"):
    with open(path) as f:
        data=json.load(f)
    return data["skills"]

def extract_skills(text,skills):
    found=[]
    for s in skills:
        if s in text:
            found.append(s)
    return list(set(found))
