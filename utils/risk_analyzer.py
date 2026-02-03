def analyze_risk(detected_clauses):
    results = []
    risk_score = 0

    for clause_type, clause in detected_clauses:
        if clause_type in ["Penalty", "Indemnity", "IP"]:
            risk = "High"
            risk_score += 3
        elif clause_type in ["Termination", "Arbitration"]:
            risk = "Medium"
            risk_score += 2
        else:
            risk = "Low"
            risk_score += 1

        results.append({
            "type": clause_type,
            "text": clause,
            "risk": risk
        })

    overall = (
        "High" if risk_score > 12 else
        "Medium" if risk_score > 6 else
        "Low"
    )

    return results, overall
