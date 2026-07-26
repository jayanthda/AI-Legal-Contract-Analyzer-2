import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)


def ask_contract(question, contract_text):

    response = client.chat.completions.create(
        model="openai/gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert legal contract assistant. "
                    "Answer ONLY using the provided contract. "
                    "Read the entire contract before answering. "
                    "If the answer exists anywhere in the contract, provide it clearly. "
                    "If the answer is partially available, explain it. "
                    "Only reply 'The contract does not contain this information.' "
                    "when the contract genuinely does not mention it."
                )
            },
            {
                "role": "user",
                "content": f"""
Contract:
{contract_text}

Question:
{question}
"""
            }
        ],
        max_completion_tokens=500
    )

    answer = response.choices[0].message.content

    if answer is None:
        return "No response received."

    return answer.strip()