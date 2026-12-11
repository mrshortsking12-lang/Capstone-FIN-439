"""Generate and validate the evidence review needed for committee handoff."""
import json
import os
import urllib.error
import urllib.request

URL = "https://genai.rcac.purdue.edu/api/chat/completions"
# Summaries from the existing Project 1 evidence ledger and deterministic screen.
SOURCES = {
    "R26": "August 6, 2026 guidance put FY2026 revenue at USD 2,650 to 2,675 million.",
    "GP": "The GOLF unadjusted close was USD 79.82 on December 31, 2025.",
    "Q26": "The June 2026 filing discusses a USD 95 million physical capex guide and a USD 25 million ERP guide.",
}


def make_prompt(result):
    return (
        "You prepare an independent challenge for a classroom investment committee. "
        "Use only the supplied evidence and screen. Explain the strongest reason to challenge "
        "the proposed allocation and name an observable event that would change your assessment. "
        "Explain the effect of later evidence on use of the historical price. Do not invent facts "
        "or numbers. Return only a JSON object with keys source_id, quote, challenge, trigger. "
        "Copy a complete source summary verbatim into quote; source_id must match it. "
        "Keep challenge and trigger under 600 characters each.\n"
        f"Evidence summaries: {json.dumps(SOURCES)}\nScreen: {json.dumps(result)}"
    )


def validate_review(raw):
    try:
        review = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError("The review must be a JSON object.") from error
    fields = {"source_id", "quote", "challenge", "trigger"}
    if not isinstance(review, dict) or review.keys() != fields:
        raise ValueError("The review fields must match the prompt.")
    if any(not isinstance(item, str) or not item.strip() or len(item) > 600
           for item in review.values()):
        raise ValueError("Review fields must be nonempty text of at most 600 characters.")
    if SOURCES.get(review["source_id"]) != review["quote"]:
        raise ValueError("The quoted summary must match the cited source exactly.")
    return review


def request_review(prompt):
    key = os.getenv("GENAI_API_KEY")
    model = os.getenv("GENAI_MODEL")
    if not key or not model:
        raise ValueError("Set GENAI_API_KEY and GENAI_MODEL to use Purdue GenAI Studio.")
    payload = {"model": model, "messages": [{"role": "user", "content": prompt}], "stream": False}
    request = urllib.request.Request(
        URL, json.dumps(payload).encode(),
        {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response)
        return data["choices"][0]["message"]["content"], data.get("model") or model
    except urllib.error.HTTPError as error:
        raise ValueError(f"Purdue API returned HTTP {error.code}. The manual route is available.") from error
    except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
        raise ValueError("Purdue API or response unavailable. The manual route is available.") from error
