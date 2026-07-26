from flask import Flask, render_template, request, jsonify
from utils.export_report import generate_report
from flask import send_file
import os

from utils.ocr import extract_text
from utils.ai_analysis import analyze_contract
from utils.clause_detector import detect_clauses
from utils.risk_analysis import calculate_risk
from utils.chat import ask_contract
from utils.webhook import share_report

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
TEMP_FOLDER = "temp"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(TEMP_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "contract" not in request.files:
        return "No file selected."

    file = request.files["contract"]

    if file.filename == "":
        return "No file selected."

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    # -------------------------------
    # Module 2 - OCR
    # -------------------------------
    text = extract_text(filepath)

    if text is None:
        return "OCR processing failed."

    # Save OCR text for chat
    with open(os.path.join(TEMP_FOLDER, "contract.txt"), "w", encoding="utf-8") as f:
        f.write(text)

    # -------------------------------
    # Module 3 - AI Analysis
    # -------------------------------
    analysis = analyze_contract(text)

    # -------------------------------
    # Module 4
    # -------------------------------
    clauses = detect_clauses(analysis)

    # -------------------------------
    # Module 5
    # -------------------------------
    risk = calculate_risk(analysis)
    
    # -------------------------------
    # Format Missing Clause Names
    # -------------------------------
    CLAUSE_NAMES = {
        "payment": "Payment Clause",
        "confidentiality": "Confidentiality Clause",
        "termination": "Termination Clause",
        "liability": "Liability Clause",
        "renewal": "Renewal Clause",
        "warranty": "Warranty Clause"
    }

    missing_display = [
        CLAUSE_NAMES.get(clause.lower(), clause)
        for clause in analysis.get("missing_clauses", [])
    ]
    
    print("Original Missing:", analysis.get("missing_clauses"))
    print("Display Missing :", missing_display)

    return render_template(
        "result.html",

        summary=analysis.get("summary", "Not Found"),
        parties=analysis.get("parties", "Not Found"),
        dates=analysis.get("important_dates", "Not Found"),

        payment=analysis.get("payment_clause", "Not Found"),
        confidentiality=analysis.get("confidentiality", "Not Found"),
        termination=analysis.get("termination", "Not Found"),
        liability=analysis.get("liability", "Not Found"),
        renewal=analysis.get("renewal", "Not Found"),
        warranty=analysis.get("warranty", "Not Found"),

        obligations=analysis.get("obligations", "Not Found"),

        risks=analysis.get("risks", ""),
        missing=missing_display,
        high_risk_statements=analysis.get("high_risk_statements", []),
        penalties=analysis.get("penalties", []),
        compliance_issues=analysis.get("compliance_issues", []),

        analysis=analysis,
        clauses=clauses,
        risk=risk
    )


@app.route("/chat", methods=["POST"])
def chat():

    question = request.form.get("question", "").strip()

    if not question:
        return jsonify({"answer": "Please enter a question."})

    contract_path = os.path.join(TEMP_FOLDER, "contract.txt")

    if not os.path.exists(contract_path):
        return jsonify({"answer": "Please upload a contract first."})

    with open(contract_path, "r", encoding="utf-8") as f:
        contract_text = f.read()

    answer = ask_contract(question, contract_text)

    return jsonify({"answer": answer})

@app.route("/share", methods=["POST"])
def share():

    recipient = request.form.get("recipient", "").strip()

    if not recipient:
        return jsonify({
            "message": "❌ Please enter a recipient email."
        })

    contract_path = os.path.join(TEMP_FOLDER, "contract.txt")

    if not os.path.exists(contract_path):
        return jsonify({
            "message": "❌ Please upload a contract first."
        })

    with open(contract_path, "r", encoding="utf-8") as f:
        contract_text = f.read()

    analysis = analyze_contract(contract_text)
    risk = calculate_risk(analysis)

    status = share_report(
        recipient,
        analysis,
        risk
    )

    if status == 200:
        return jsonify({
            "message": "✅ Report successfully sent to Make.com!"
        })

    return jsonify({
        "message": f"❌ Failed to send report (Status Code: {status})"
    })

@app.route("/export")
def export():

    contract_path = os.path.join("temp", "contract.txt")

    if not os.path.exists(contract_path):
        return "No report available."

    with open(contract_path, "r", encoding="utf-8") as f:
        text = f.read()

    analysis = analyze_contract(text)
    clauses = detect_clauses(analysis)
    risk = calculate_risk(analysis)

    pdf_path = generate_report(
        analysis,
        clauses,
        risk
    )

    return send_file(
        pdf_path,
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)