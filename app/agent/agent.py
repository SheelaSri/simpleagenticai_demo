from app.agent.metrics import Metrics
from app.agent.schemas import AgentResponse, AgentStep
from app.agent.planner import next_action
from app.tools.research import web_research

MAX_STEPS = 5

def run_agent(goal: str) -> AgentResponse:
    metrics = Metrics()
    steps: list[AgentStep] = []
    observations: list[str] = []

    for _ in range(MAX_STEPS):
        metrics.step()

        action = next_action(goal, observations)
        steps.append(AgentStep(step="Action", observation=action))

        if action.startswith("SEARCH:"):
            query = action.replace("SEARCH:", "").strip()
            result = web_research(query)
            observations.append(result)
            steps.append(AgentStep(step="Observation", observation=result))

        elif action.startswith("SUMMARIZE"):
            summary = "\n".join(observations)
            observations.append(summary)
            steps.append(AgentStep(step="Summary", observation=summary))

        elif action.startswith("FINISH:"):
            final = action.replace("FINISH:", "").strip()
            return AgentResponse(
                result=final,
                steps=steps,
                metrics=metrics.summary()
            )

        else:
            steps.append(
                AgentStep(step="Error", observation="Unknown action. Stopping.")
            )
            break

    return AgentResponse(
        result="Agent stopped due to step limit.",
        steps=steps,
        metrics=metrics.summary()
    )
