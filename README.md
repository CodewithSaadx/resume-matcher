# Resume Matcher

An AI tool that compares a resume to a job description and returns a match score, matching skills, missing skills, and advice.

## Tech

- Python
- Google Gemini API
- Pydantic (structured JSON output)

## How to run

```
pip install -r requirements.txt
```

Create a `.env` file:

```
GEMINI_API_KEY=your_key
```

Add `resume.txt` and `job.txt`, then run:

```
python matcher.py
```

## Example output

```
Score: 85
Matching: ['Python', 'RAG', 'Prompt engineering']
Missing: ['TypeScript', 'MCP']
```
