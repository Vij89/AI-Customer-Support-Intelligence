
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing in .env file")

# Connect to Groq
client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-120b"


# FUNCTION 1: Customer Ticket Analysis
def analyze_ticket(message):

    prompt = f"""
    You are an expert customer support analyst.

    Analyze this customer complaint:

    {message}

    Provide:
    1. Category
    2. Sentiment
    3. Priority (High, Medium or Low)
    4. Suggested customer reply

    Keep the response professional and clear.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# FUNCTION 2: General AI Chatbot
def ask_ai(question):

    prompt = f"""
    You are a helpful and intelligent AI assistant.

    Understand the user's question and answer
    clearly in simple language.

    You can explain concepts, write emails,
    provide examples and answer general questions.

    User question: {question}
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )

    return response.choices[0].message.content

def ask_data_ai(question, data_summary):

    prompt = f"""
    You are an expert Data Analyst.

    Answer the user's question using the dataset information below.
    Do not invent numbers or facts.
    If the answer is not available, say so clearly.

    DATASET INFORMATION:
    {data_summary}

    USER QUESTION:
    {question}

    Give a clear and simple answer.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


def ask_data_ai(question, data_summary):

    prompt = f"""
    You are an expert Data Analyst.

    Answer the user's question using the dataset information below.
    Do not invent numbers or facts.
    If the answer is not available, say so clearly.

    DATASET INFORMATION:
    {data_summary}

    USER QUESTION:
    {question}

    Give a clear and simple answer.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content
