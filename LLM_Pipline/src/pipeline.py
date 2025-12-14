from src.chat_parser import extract_ai_answers
from src.context_parser import extract_context_texts
from src.evaluator import evaluate_answer


def run_pipeline(chat_json, context_json):
    ai_answers = extract_ai_answers(chat_json)
    context_texts = extract_context_texts(context_json)

    if not context_texts:
        raise ValueError("No valid context text found in context.json")

    results = []

    print("\n--- LLM Evaluation Report ---\n")

    for ans in ai_answers:
        evaluation = evaluate_answer(ans["text"], context_texts)

        print(f"Turn {ans['turn_id']}")
        print(f"Answer: {ans['text']}")
        print(f"Evaluation: {evaluation}")
        print("-" * 50)

        results.append({
            "turn_id": ans["turn_id"],
            "answer": ans["text"],
            "evaluation": evaluation
        })

    return results
