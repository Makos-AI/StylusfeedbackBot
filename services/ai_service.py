from openai import OpenAI 
from config import DEEPSEEK_API_KEY


clint = OpenAI(
    api_key = DEEPSEEK_API_KEY,
    base_url = "htps://api.deepseek.com"
)

def classify_complaint(text: str) -> str:

    prompt = f"""
Classify the complaint into one category:
UX, Backend, Performance, Payment, Other

Complaint:
{text}

Return only the category.
"""

    response = client.chatCompletion.create(
        model="deepseek-chat",
        messages=[{"role": "system", "contet": "Classify the complaint into one category: UX< backend Performance, Payment, Other."},
            {"role":"user","content":text}
            ]
    )

    return response.choices[0].message.content.strip()


def detect_priority(text: str) -> str :

    prompt = f"""
Classify severity level:
LOW, MEDIUM, HIGH, CRITICAL

Complaint:
{text}

Return only the level.
"""

    response = client.chatCompletion.create(
        model="deepseek-chat",
        messages=[{"role": "system", "content": "Classify the priority: OW, MEDIUM, HIGH, CRITICAL."},
            {"role":"user","content":prompt}]
    )

    return response.choices[0].message.content.strip()


def ask_ai(message: str) -> str:

    response = client.chatCompletion.create(
        model="deepseek-chat",
        messages=[{"role": "system", "content": "You are Stylus AI assistant, help users with complaints, suggestions, and support."},
            {"role":"user","content":message}]
    )

    return response.choices[0].message.content