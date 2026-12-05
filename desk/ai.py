"""The one place the app talks to an AI model.

Always call it as:

    from desk import ai
    reply = ai.ask_llm(prompt)

Not `from desk.ai import ask_llm`: Darbni's tests swap ai.ask_llm for a fake model, and that
import would keep this real one. No model is connected yet, so ask_llm raises, like a model that
is down: every feature that uses AI needs a fallback for that. To try your feature, swap it in a
test (see README.md, "The AI rule").
"""


def ask_llm(prompt: str) -> str:
    raise RuntimeError("No AI model is connected (desk/ai.py).")
