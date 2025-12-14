import math

def text_to_vector(text):
    """
    Simple deterministic text → vector conversion
    (used only to demonstrate evaluation logic)
    """
    return [
        len(text),
        sum(ord(c) for c in text) % 1000
    ]

def cosine_similarity(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    mag1 = math.sqrt(sum(a * a for a in v1))
    mag2 = math.sqrt(sum(b * b for b in v2))

    if mag1 == 0 or mag2 == 0:
        return 0.0

    return dot / (mag1 * mag2)
