from pydantic import BaseModel
from typing import Optional


# Request model from user
class TaskRequest(BaseModel):
    task: str


# Response model from agent
class AgentResponse(BaseModel):
    task_id: str
    status: str
    result: Optional[str] = None
    error: Optional[str] = None