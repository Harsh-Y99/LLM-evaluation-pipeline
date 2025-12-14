# LLM Response Evaluation Pipeline

## Overview
This project implements a Python-based evaluation pipeline to automatically assess the reliability of LLM-generated responses in real time. The pipeline evaluates AI answers against retrieved context data (from a vector database) to measure relevance, completeness, hallucination risk, latency, and estimated cost.

The solution is designed to be lightweight, modular, and scalable, making it suitable for production environments with high-volume human–AI interactions.


## Input
The pipeline takes **two JSON files** as input:

1. **Chat Conversation JSON**  
   Contains the complete chat history, including user messages and AI-generated responses.

2. **Context Vector JSON**  
   Contains context chunks retrieved from a vector database for a specific user query. These chunks represent the knowledge used by the LLM while generating its response.

---

## Evaluation Parameters
Each AI response is evaluated using the following metrics:

### 1. Response Relevance
Measures how closely the AI response matches the retrieved context using text similarity.

### 2. Hallucination / Factual Accuracy
If the relevance score falls below a defined threshold, the response is flagged as potentially hallucinated.

### 3. Response Completeness
Approximated using response length to ensure that answers provide sufficient informational coverage.

### 4. Latency
Measures the time taken to evaluate each AI response (in milliseconds).

### 5. Estimated Cost
Estimates the cost of evaluating the response based on token/word count, assuming a per-token processing cost.

---

## Architecture
Chat JSON
↓
Chat Parser
↓
AI Responses
↓
Evaluator ← Context Parser ← Context Vector JSON
↓
Evaluation Metrics

### Components
- **chat_parser.py** – Extracts AI-generated responses from the chat JSON.
- **context_parser.py** – Safely extracts valid context text chunks from the context JSON.
- **evaluator.py** – Computes relevance, hallucination flag, completeness, latency, and cost.
- **pipeline.py** – Orchestrates the full evaluation flow.
- **run_pipeline.py** – Entry point to execute the pipeline.

---

## Why This Design?
This design was chosen over more complex alternatives for the following reasons:

- **Modularity**: Each component is independent and easy to replace or upgrade.
- **Low Latency**: Avoids external LLM or embedding API calls during evaluation.
- **Cost Efficiency**: Uses lightweight string-based similarity as a baseline.
- **Robustness**: Defensive JSON parsing handles missing keys, malformed entries, and inconsistent data.
- **Real-Time Friendly**: Suitable for online evaluation scenarios where responses must be checked instantly.

More complex embedding-based or LLM-based evaluators can be added later without changing the pipeline structure.

---

## Latency & Cost Optimization at Scale
If this pipeline is executed at scale (millions of daily conversations):

- No external network or API calls are made during evaluation.
- All computations run locally with linear time complexity.
- Evaluation cost grows proportionally with response length.
- The pipeline can be parallelized per conversation.
- Lightweight similarity and heuristics ensure predictable performance.

This makes the system suitable for real-time evaluation with minimal operational cost.

## Error Handling & Real-World Considerations
During development, several real-world data issues were handled:
- JSON comments and trailing commas causing parsing errors.
- Missing or inconsistent keys in context data.
- Partial or malformed context entries.
- Defensive checks to prevent pipeline crashes.

These measures ensure robustness when working with real production data.


## Limitations & Future Improvements
- Character-level similarity is used as a proxy for semantic relevance.
- Some well-grounded responses may be conservatively flagged as hallucinated.
- Embedding-based similarity (e.g., sentence transformers) can be integrated for improved accuracy.
- Completeness and factual accuracy can be further refined using structured QA checks.


Run the pipeline:
python run_pipeline.py

Output

The script prints a detailed evaluation report for each AI response, including:

Relevance score
Hallucination flag
Completeness score
Latency (ms)
Estimated cost



## EXAMPLE
Turn 10
Answer: For Gopal Mansion, an air-conditioned room with TV and bath is Rs 800 per night. **We also offer specially subsidized air-conditioned rooms at our clinic for Rs 2000 (US $50) per night, and non-AC rooms for Rs 1500 (US$ 40) per night, including free breakfast.** Happy Home Hotel, which is a 5-minute walk from our clinic, offers single rooms for Rs 1400 and double rooms for Rs 2000. To discuss your specific needs and coordinate your visit, you can [book a consultation call](https://pages.razorpay.com/ivfconsultation) with Dr. Malpani.
Evaluation: {'relevance_score': 0.235, 'hallucinated': True, 'completeness_score': 1.0, 'latency_ms': 130.33, 'estimated_cost_usd': 0.00086}

Code Style
The project follows PEP-8 guidelines where applicable.

Notes
This code is my original work and was developed specifically for this assignment.
No proprietary data or external APIs are used.
The solution can be extended into a production-ready system with minimal changes.