# Agentic AI Demo (FastAPI + Streamlit)

This repository demonstrates how to build a **minimal Agentic AI system** using Python, FastAPI, Streamlit, and OpenAI.

The goal of this project is to show **how an AI agent plans, takes actions, observes results, and decides when to stop** — not just how it answers questions like a chatbot.

---

## 🧠 What is Agentic AI?

Agentic AI goes beyond single-response chatbots.

An **agent**:
1. Receives a goal
2. Plans what to do
3. Chooses actions
4. Executes tools
5. Observes results
6. Decides when it is done

This demo focuses on **control, safety, and transparency** rather than raw data accuracy.

---

## 🌱 Project Structure

```text
app/
 ├── agent/
 │   ├── agent.py        # Agent loop (plan → act → observe → stop)
 │   ├── planner.py      # LLM decision logic
 │   ├── metrics.py      # Latency + step tracking
 │   └── schemas.py      # Response models
 ├── tools/
 │   └── research.py     # Research tool (stubbed)
 ├── llm/
 │   └── openai_client.py
 └── main.py             # FastAPI entrypoint

ui/
 └── streamlit_app.py    # Streamlit UI

docker-compose.yml
Dockerfile
requirements.txt
