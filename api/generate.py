# api/generate.py
import os
import json
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import google.generativeai as genai

# Configure API key
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", "")
genai.configure(api_key=GOOGLE_API_KEY)

MODEL_ID = "models/gemini-1.5-flash"

app = FastAPI()

class GenerateBody(BaseModel):
    topic: str

def call_gemini(prompt: str) -> str:
    """
    Calls Gemini with a simple text prompt and returns text.
    """
    model = genai.GenerativeModel(MODEL_ID)
    resp = model.generate_content(prompt)
    try:
        return (resp.text or "").strip()
    except Exception:
        try:
            # Fallback if structure differs
            return json.dumps(resp.candidates[0].content.parts)
        except Exception:
            return ""

def sme_agent(topic: str) -> str:
    prompt = f"""
You are a Subject Matter Expert (SME).
Summarize the latest academic research, breakthroughs, and open challenges in "{topic}".
Be concise but cover 6–8 key points. Include 2-3 seminal areas (no links needed).
"""
    return call_gemini(prompt)

def industry_analyst_agent(topic: str) -> str:
    prompt = f"""
You are an Industry Analyst.
For "{topic}", list:
- Top 6 in-demand skills (bullets)
- 4 current toolchains / frameworks
- 3 emerging technologies
- 3 common real-world use cases
Keep it crisp and industry-focused.
"""
    return call_gemini(prompt)

def instructional_designer_agent(topic: str, research: str, industry: str) -> str:
    prompt = f"""
You are an Instructional Designer.
Create a detailed curriculum for "{topic}" using the following inputs.

[RESEARCH INSIGHTS]
{research}

[INDUSTRY INSIGHTS]
{industry}

STRUCTURE:
- 6–8 Modules with clear titles
- 3–5 Subtopics per Module
- Hands-on projects (at least 3)
- Research insights mapped to modules
- Industry trends mapped to modules
- Assessment plan and rubrics overview
- Prerequisites and estimated duration

Format with headings, bullets, and short paragraphs.
"""
    return call_gemini(prompt)

@app.post("/")
async def generate(request: Request):
    if not GOOGLE_API_KEY:
        return JSONResponse(status_code=500, content={"error": "Missing GOOGLE_API_KEY in environment."})
    try:
        body = await request.json()
        topic = (body.get("topic") or "").strip()
        if not topic:
            return JSONResponse(status_code=400, content={"error": "Topic is required."})

        research = sme_agent(topic)
        industry = industry_analyst_agent(topic)
        curriculum = instructional_designer_agent(topic, research, industry)

        return JSONResponse(content={
            "topic": topic,
            "research": research,
            "industry": industry,
            "curriculum": curriculum
        })
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
