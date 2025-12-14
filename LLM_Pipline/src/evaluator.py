import time
from difflib import SequenceMatcher


def text_similarity(a, b):
    """Simple similarity score between two texts"""
    return SequenceMatcher(None, a, b).ratio()


def evaluate_answer(answer_text, context_texts):
    """
    Evaluates an LLM answer on:
    - Relevance
    - Hallucination
    - Completeness
    - Latency
    - Estimated Cost
    """

    start_time = time.time()

    # -------- Relevance --------
    similarities = []
    for ctx in context_texts:
        sim = text_similarity(answer_text, ctx["text"])
        similarities.append(sim)

    max_similarity = round(max(similarities), 3) if similarities else 0.0

    # -------- Hallucination --------
    hallucinated = max_similarity < 0.75

    # -------- Completeness --------
    word_count = len(answer_text.split())
    completeness_score = round(min(word_count / 60, 1.0), 2)

    # -------- Latency --------
    latency_ms = round((time.time() - start_time) * 1000, 2)

    # -------- Cost (Estimated) --------
    estimated_cost = round(word_count * 0.00001, 6)

    return {
        "relevance_score": max_similarity,
        "hallucinated": hallucinated,
        "completeness_score": completeness_score,
        "latency_ms": latency_ms,
        "estimated_cost_usd": estimated_cost
    }
