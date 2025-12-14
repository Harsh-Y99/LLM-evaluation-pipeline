import json
from src.pipeline import run_pipeline

with open("data/chat.json", "r", encoding="utf-8") as f:
    chat_json = json.load(f)

with open("data/context.json", "r", encoding="utf-8") as f:
    context_json = json.load(f)

results = run_pipeline(chat_json, context_json)

print("\n--- LLM Evaluation Report ---\n")
for r in results:
    print(f"Turn {r['turn_id']}")
    print(f"Answer: {r['answer']}")
    print(f"Evaluation: {r['evaluation']}")
    print("-" * 50)
