
import json
import requests


def generate_structured_report(topic, papers, api_key, model):

    if not topic or not topic.strip():
        raise ValueError("Research topic cannot be empty.")

    if not papers:
        raise ValueError("No research papers provided.")

    paper_details = []

    for paper in papers:
        paper_details.append({
            "title": paper.get("title", ""),
            "abstract": paper.get("abstract", ""),
            "url": paper.get("url", "")
        })

    prompt = f"""
You are an academic research assistant.

Research topic: {topic}

Analyze these research papers:
{json.dumps(paper_details, ensure_ascii=False)}

Return a JSON object with exactly these keys:

{{
    "topic": "Research topic",
    "overall_summary": "Short research summary",
    "key_findings": ["Finding 1", "Finding 2"],
    "common_themes": ["Theme 1", "Theme 2"],
    "research_limitations": ["Limitation 1"],
    "future_research": ["Future direction 1"]
}}

Use only information supported by the supplied paper details.
Return valid JSON only. Do not use Markdown code fences.
"""

    model_name = model if model.startswith("models/") else f"models/{model}"

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/"
        f"{model_name}:generateContent"
    )

    payload = {
        "contents": [
            {"parts": [{"text": prompt}]}
        ],
        "generationConfig": {
            "responseMimeType": "application/json"
        }
    }

    response = requests.post(
        url,
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key
        },
        json=payload,
        timeout=120
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Gemini API error {response.status_code}: "
            f"{response.text[:1000]}"
        )

    result = response.json()
    candidates = result.get("candidates", [])

    if not candidates:
        raise RuntimeError("Gemini returned no response candidates.")

    parts = candidates[0].get("content", {}).get("parts", [])
    output = "".join(part.get("text", "") for part in parts)

    if not output:
        raise RuntimeError("Gemini returned an empty response.")

    try:
        report = json.loads(output)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Gemini returned invalid JSON: {error}"
        )

    required_keys = [
        "topic",
        "overall_summary",
        "key_findings",
        "common_themes",
        "research_limitations",
        "future_research"
    ]

    for key in required_keys:
        if key not in report:
            raise ValueError(f"Missing required JSON field: {key}")

    return report


print("Gemini research module created successfully!")
