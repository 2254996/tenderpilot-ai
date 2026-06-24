import os
from fastapi import FastAPI
from openai import OpenAI

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/")
def home():
    return {"status": "TenderPilot AI online", "version": "v1"}

@app.get("/analyze")
def analyze(text: str):
    prompt = f"""
You are TenderPilot AI for Artnovi Studio LLC in Dubai.

Artnovi services:
- multimedia shows
- projection mapping
- immersive experiences
- interactive installations
- museum / visitor centre content
- opening ceremonies
- National Day shows
- LED / AV / digital content
- creative concepts and storytelling

Analyze this tender:

{text}

Return:
1. Short summary
2. Client / authority if visible
3. Deadline if visible
4. Artnovi fit score from 1 to 10
5. Why it fits or does not fit
6. Required services
7. Risks
8. Recommended action: BID / MAYBE / DO NOT BID
9. First email draft to ask for clarification
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a senior tender analyst for creative multimedia and event production companies."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        return {
            "analysis": response.choices[0].message.content
        }

    except Exception as e:
        return {"error": str(e)}
