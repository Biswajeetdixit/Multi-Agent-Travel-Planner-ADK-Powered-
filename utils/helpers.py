import json


def safe_json_parse(text: str) -> dict:
    """
    Safely converts LLM output text into a Python dictionary.

    Why needed?
    - LLMs sometimes return extra text
    - This prevents your app from crashing

    Input:
        text (str) -> LLM response

    Output:
        dict -> Parsed JSON or empty dict
    """

    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {}
