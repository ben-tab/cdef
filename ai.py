import requests
import json
import re

URL = "http://localhost:11434/api/generate"

def extract_json(text):
    text = text.strip()

    # remove md fences if present
    text = re.sub(r"```json|```", "", text)

    # extract first json block
    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No JSON found in LLM output")

    return json.loads(text[start:end+1])
    
def generate_documentation(function_code):
    prompt = f"""
You are a documentation generator for C code.

Your task is to analyze a single C function and produce structured documentation.

RULES:
- Return ONLY valid JSON.
- Do NOT include markdown, explanations, or extra text.
- Do NOT describe implementation details.
- Focus on WHAT the function does, not how it does it.
- Be concise and precise.

OUTPUT FORMAT:
{{
  "brief": "one sentence describing what the function does",
  "params": {{
    "param_name": "description"
  }},
  "return": "description of return value (or empty string if void)"
}}

IMPORTANT:
- Use parameter names exactly as written in the function signature.
- If there are no parameters, return an empty object for "params".
- If return type is void, set "return" to an empty string.

FUNCTION:
{function_code}
"""

    payload = {
        "model": "llama3.2",
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    response = requests.post(URL, json=payload)

    data = response.json()["response"]

    # print(data)

    return extract_json(data)
