# AI Engineer Journey

Backend/Java engineer building AI engineering skills in public: LLM apps, RAG, agents, and production patterns.

## Day 1
Set up Python 3.12 and made my first LLM API call with Gemini. Learned that model choice drives latency and cost: a thinking model used 462 thought tokens (593 total), while flash-lite answered with 0 thought tokens (77 total).

Next: Python refresher for Java devs and prompt engineering.

## Day 2
Python refresher for Java devs: dicts, lists, functions, loops, comprehensions, classes, try/except, and async/await. Key insight: Python async uses a single-thread event loop, so waiting on LLM APIs costs almost nothing compared with a thread per task.
