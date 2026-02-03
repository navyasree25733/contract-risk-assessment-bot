def explain_clause(clause_type):
    explanations = {
        "Penalty": "This clause may impose financial penalties if terms are violated.",
        "Termination": "This clause explains how and when the contract can be ended.",
        "Indemnity": "This clause transfers legal or financial responsibility.",
        "IP": "This clause defines ownership of intellectual property.",
        "Confidentiality": "This clause protects sensitive business information.",
        "Arbitration": "This clause defines how disputes will be resolved."
    }
    return explanations.get(clause_type, "General contract clause.")
