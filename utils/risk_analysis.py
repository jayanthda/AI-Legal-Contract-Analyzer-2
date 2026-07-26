def calculate_risk(analysis):
    """
    Module 5 - Risk Analysis

    Calculates a risk score using the AI analysis.
    Higher score = Better contract
    Lower score = Higher risk
    """

    score = 100

    # -----------------------------
    # Missing / Not Specified Clauses
    # -----------------------------
    missing = analysis.get("missing_clauses", [])

    deductions = {
        "payment": 8,
        "confidentiality": 25,
        "termination": 15,
        "liability": 15,
        "renewal": 5,
        "warranty": 8
    }

    for clause in missing:
        clause = clause.strip().lower()

        if clause in deductions:
            score -= deductions[clause]

    # -----------------------------
    # High Risk Statements
    # -----------------------------
    high_risk = analysis.get("high_risk_statements", [])

    score -= len(high_risk) * 3

    # -----------------------------
    # Penalties
    # -----------------------------
    penalties = analysis.get("penalties", [])

    score -= len(penalties) * 2

    # -----------------------------
    # Compliance Issues
    # -----------------------------
    compliance = analysis.get("compliance_issues", [])

    score -= len(compliance) * 3

    # -----------------------------
    # Clamp score
    # -----------------------------
    score = max(0, min(100, score))

    # -----------------------------
    # Risk Level
    # -----------------------------
    if score >= 80:
        level = "LOW"
    elif score >= 60:
        level = "MEDIUM"
    else:
        level = "HIGH"

    return {
        "score": score,
        "level": level,
        "missing_clauses": missing,
        "high_risk_statements": high_risk,
        "penalties": penalties,
        "compliance_issues": compliance
    }