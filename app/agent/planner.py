from app.llm.openai_client import chat

SYSTEM_PROMPT = """
You are an agent that can take ONE action at a time.

Available actions:
- SEARCH: <search query>
- SUMMARIZE
- FINISH: <final answer>

Rules:
- Do not repeat the same SEARCH query twice
- After at most 2 SEARCH actions, use SUMMARIZE
- Use FINISH after SUMMARIZE
"""

def next_action(goal: str, observations: list[str]) -> str:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Goal: {goal}"},
    ]

    if observations:
        messages.append({
            "role": "assistant",
            "content": "Observations so far:\n" + "\n".join(observations)
        })

    return chat(messages).strip()
