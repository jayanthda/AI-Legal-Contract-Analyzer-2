import os

import json

from dotenv import load_dotenv

from openai import OpenAI



load_dotenv()



API_KEY = os.getenv("OPENROUTER_API_KEY")

print("API Key Loaded:", bool(API_KEY))



client = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key=API_KEY

)







def analyze_contract(contract_text):




    prompt = f"""

You are an experienced legal contract analyst.



Analyze the following legal contract.



Return ONLY a valid JSON object.



Rules:

- Return ONLY JSON.

- Do NOT use Markdown.

- Do NOT use code blocks.

- Do NOT invent information.

- If a clause is present, set status to "Present".

- If a clause exists but is incomplete, set status to "Partial".

- If the contract does not explicitly specify a clause, set the status to "Not Specified".

- If the document is incomplete and you cannot determine something, return "Not Determinable".

- Keep explanations short (1-2 sentences).

- Treat representations such as Authority, No Conflict, Valid Execution, or Authorization to Sign as warranty-related provisions.

- Do not mark a clause as "Not Specified" if equivalent legal language exists under a different heading. Use "Partial" when the intent of the clause is substantially covered.

- If a clause is not applicable to the contract type (e.g., Payment in an NDA), return "Not Specified" rather than assuming it is missing or an error.

Return EXACTLY this JSON structure:



{{

    "summary": "",

    "parties": "",

    "important_dates": "",



    "payment_clause": "",

    "confidentiality": "",

    "termination": "",

    "liability": "",

    "renewal": "",

    "warranty": "",



    "obligations": "",



    "clause_status": {{

    "payment": "Present | Partial | Not Specified",

    "confidentiality": "Present | Partial | Not Specified",

    "termination": "Present | Partial | Not Specified",

    "liability": "Present | Partial | Not Specified",

    "renewal": "Present | Partial | Not Specified",

    "warranty": "Present | Partial | Not Specified"

    }},



    "high_risk_statements": [],



    "penalties": [],



    "compliance_issues": [],



    "missing_clauses": []

}}



Instructions:



1. Write a concise summary.

2. Identify all parties.

3. Extract important dates.

4. Explain each clause briefly in one or two sentences.

5. Determine each clause status:

- Present

- Partial

- Not Specified

6. Populate the "missing_clauses" field with clauses that are Not Specified in the analyzed contract.

7. Identify contractual risks including:

   - missing confidentiality

   - missing termination

   - missing liability

   - vague obligations

   - restrictive payment terms

   - unlimited liability

   - operational risks

8. Extract any penalties.

9. Identify any compliance issues.



Contract:



{contract_text}

"""



    print("OCR Length:", len(contract_text))

    print("Prompt Length:", len(prompt))



    response = client.chat.completions.create(

        model="openai/gpt-4.1-mini",

        messages=[

            {

                "role": "user",

                "content": prompt

            }

        ],

        response_format={"type": "json_object"},

        max_completion_tokens=1200

    )



    content = response.choices[0].message.content



    print("\n========== RAW RESPONSE ==========")

    print(repr(content))

    print("==================================")



    if not content:

        raise Exception("Empty response from model.")



    # Remove markdown if present

    content = content.strip()



    if content.startswith("```json"):

        content = content[len("```json"):]



    if content.startswith("```"):

        content = content[3:]



    if content.endswith("```"):

        content = content[:-3]



    content = content.strip()



    print("\n========== CLEANED RESPONSE ==========")

    print(repr(content))

    print("======================================")



    analysis = json.loads(content)

    analysis.setdefault("summary", "")

    analysis.setdefault("parties", "")

    analysis.setdefault("important_dates", "")

    analysis.setdefault("payment_clause", "")

    analysis.setdefault("confidentiality", "")

    analysis.setdefault("termination", "")

    analysis.setdefault("liability", "")

    analysis.setdefault("renewal", "")

    analysis.setdefault("warranty", "")

    analysis.setdefault("obligations", "")

    analysis.setdefault("clause_status", {})

    analysis.setdefault("high_risk_statements", [])

    analysis.setdefault("penalties", [])

    analysis.setdefault("compliance_issues", [])

    analysis.setdefault("missing_clauses", [])



    return analysis