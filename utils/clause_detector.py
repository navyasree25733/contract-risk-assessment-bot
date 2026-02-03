import json

with open("data/clause_templates.json") as f:
    CLAUSES = json.load(f)

def detect_clauses(clauses):
    detected = []
    for clause in clauses:
        for name, keywords in CLAUSES.items():
            for kw in keywords:
                if kw.lower() in clause.lower():
                    detected.append((name, clause))
                    break
    return detected
