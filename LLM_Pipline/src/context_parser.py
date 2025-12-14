def extract_context_texts(context_json):
    """
    Safely extract context text chunks from context JSON
    Skips entries that do not contain text
    """
    contexts = []

    vector_data = context_json.get("data", {}).get("vector_data", [])

    for item in vector_data:
        text = item.get("text")
        if text and isinstance(text, str):
            contexts.append({"text": text})

    return contexts
