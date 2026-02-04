from fastapi import FastAPI
from app.agent.agent import run_agent

app = FastAPI(title="Agentic AI Demo")

@app.post("/run")
def run(goal: str):
    return run_agent(goal)
