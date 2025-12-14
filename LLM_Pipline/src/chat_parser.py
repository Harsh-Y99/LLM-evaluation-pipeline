def extract_ai_answers(chat_json):
    """
    Extract AI/Chatbot responses from conversation JSON
    """
    ai_answers = []

    turns = chat_json.get("conversation_turns", [])
    for idx, turn in enumerate(turns):
        if turn.get("role") in ["AI/Chatbot", "assistant", "AI"]:
            ai_answers.append({
                "turn_id": idx,
                "text": turn.get("message", "")
            })

    return ai_answers
