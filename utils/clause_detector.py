def detect_clauses(analysis):
    """
    Module 4 - Clause Identification

    Uses the AI analysis returned by OpenRouter to determine
    whether each important clause is Present, Missing or Partial.
    """

    clause_status = analysis.get("clause_status", {})

    return {
        "Payment": clause_status.get("payment", "Not Found"),
        "Confidentiality": clause_status.get("confidentiality", "Not Found"),
        "Termination": clause_status.get("termination", "Not Found"),
        "Liability": clause_status.get("liability", "Not Found"),
        "Renewal": clause_status.get("renewal", "Not Found"),
        "Warranty": clause_status.get("warranty", "Not Found"),
    }