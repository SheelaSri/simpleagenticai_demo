from pydantic import BaseModel
from typing import List, Optional

class AgentStep(BaseModel):
    step: str
    observation: Optional[str]

class AgentResponse(BaseModel):
    result: str
    steps: List[AgentStep]
    metrics: dict
