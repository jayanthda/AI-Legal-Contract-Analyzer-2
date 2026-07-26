import requests

# Replace with your Make.com Webhook URL
WEBHOOK_URL = "https://hook.eu1.make.com/zgfar2y8214tjetycjxoj2iv83xarica"


def share_report(recipient, analysis, risk):

    payload = {

        "recipient": recipient,

        "summary": analysis.get("summary"),

        "parties": analysis.get("parties"),

        "important_dates": analysis.get("important_dates"),

        "payment_clause": analysis.get("payment_clause"),

        "confidentiality": analysis.get("confidentiality"),

        "termination": analysis.get("termination"),

        "liability": analysis.get("liability"),

        "renewal": analysis.get("renewal"),

        "warranty": analysis.get("warranty"),

        "obligations": analysis.get("obligations"),

        "risk_score": risk["score"],

        "risk_level": risk["level"],

        "missing_clauses": analysis.get("missing_clauses"),

        "high_risk_statements": analysis.get("high_risk_statements"),

        "penalties": analysis.get("penalties"),

        "compliance_issues": analysis.get("compliance_issues")

    }

    response = requests.post(
        WEBHOOK_URL,
        json=payload
    )

    return response.status_code