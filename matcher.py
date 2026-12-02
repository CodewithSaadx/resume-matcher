from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client()

# The shape we want the AI's answer in
class MatchResult(BaseModel):
    score: int                 # 0-100
    matching_skills: list[str]
    missing_skills: list[str]
    advice: str

resume = open("resume.txt", encoding="utf-8").read()
job = open("job.txt", encoding="utf-8").read()

prompt = f"""Compare this resume to the job description.
Give a match score from 0 to 100.

RESUME:
{resume}

JOB DESCRIPTION:
{job}"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_schema": MatchResult,
    },
)

result = response.parsed   # a MatchResult object, not loose text

print("Score:", result.score)
print("Matching:", result.matching_skills)
print("Missing:", result.missing_skills)
print("Advice:", result.advice)