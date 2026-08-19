import json
import os
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def analyze_resume(resume_text, user_goal):
    prompt = f"""
You are an experienced Software Engineer and Hiring Manager.

Analyze the following resume according to the user's career goal.

User Goal:
{user_goal}

Resume:
{resume_text}

Instructions:
1. Extract ONLY relevant technical skills.
2. Ignore unrelated skills.
3. Identify missing skills required for the goal.
4. Create a step-by-step learning roadmap.
5. Generate 10 interview questions.
6. Return ONLY valid JSON.

Output format:

{{
    "skills": [],
    "missing_skills": [],
    "roadmap": [],
    "interview_questions": []
}}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        text = response.text.strip()

        # Extract JSON if Gemini adds extra text
        start = text.find("{")
        end = text.rfind("}") + 1

        if start == -1 or end == 0:
            raise ValueError("No valid JSON found in response.")

        json_text = text[start:end]

        return json.loads(json_text)

    except Exception as e:
        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": str(e)
        }