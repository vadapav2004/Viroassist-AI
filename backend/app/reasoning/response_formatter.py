def format_response(raw_response: str) -> dict:
    """
    Format the LLM response into a JSON object.
    """

    return {
        "assistant": "ViroAssist",
        "response": raw_response
    }
