from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

REPORT_FOLDER = "reports"
os.makedirs(REPORT_FOLDER, exist_ok=True)


def generate_report(analysis, clauses, risk):

    filepath = os.path.join(REPORT_FOLDER, "Legal_Contract_Report.pdf")

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filepath)

    story = []

    story.append(Paragraph("<b>AI LEGAL CONTRACT ANALYSIS REPORT</b>", styles["Title"]))

    story.append(Paragraph("<br/><b>Summary</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("summary", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Parties</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("parties", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Important Dates</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("important_dates", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Payment Clause</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("payment_clause", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Confidentiality</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("confidentiality", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Termination</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("termination", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Liability</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("liability", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Renewal</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("renewal", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Warranty</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("warranty", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Obligations</b>", styles["Heading2"]))
    story.append(Paragraph(analysis.get("obligations", ""), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Clause Identification</b>", styles["Heading2"]))

    for clause, status in clauses.items():
        story.append(Paragraph(f"{clause}: {status}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Risk Analysis</b>", styles["Heading2"]))
    story.append(Paragraph(f"Risk Score : {risk['score']}/100", styles["BodyText"]))
    story.append(Paragraph(f"Risk Level : {risk['level']}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>High Risk Statements</b>", styles["Heading2"]))

    for item in analysis.get("high_risk_statements", []):
        story.append(Paragraph("• " + item, styles["BodyText"]))

    story.append(Paragraph("<br/><b>Missing Clauses</b>", styles["Heading2"]))

    for item in analysis.get("missing_clauses", []):
        story.append(Paragraph("• " + item, styles["BodyText"]))

    story.append(Paragraph("<br/><b>Penalties</b>", styles["Heading2"]))

    penalties = analysis.get("penalties", [])

    if penalties:
        for item in penalties:
            story.append(Paragraph("• " + item, styles["BodyText"]))
    else:
        story.append(Paragraph("None", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Compliance Issues</b>", styles["Heading2"]))

    compliance = analysis.get("compliance_issues", [])

    if compliance:
        for item in compliance:
            story.append(Paragraph("• " + item, styles["BodyText"]))
    else:
        story.append(Paragraph("None", styles["BodyText"]))

    doc.build(story)

    return filepath