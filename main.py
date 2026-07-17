from fastapi import FastAPI

from models import TaskRequest, AgentResponse
from task_manager import TaskManager
from error_handler import validate_task, handle_agent_error


app = FastAPI(
    title="AI Agent API Service",
    description="REST API for executing AI Agent tasks",
    version="1.0"
)


# Initialize Task Manager
task_manager = TaskManager()


# Health Check API
@app.get("/health")
def health_check():

    return {
        "status": "running",
        "service": "AI Agent API Service"
    }



# Agent Task API
@app.post("/agent/run", response_model=AgentResponse)
def run_agent(request: TaskRequest):

    try:

        # Validate task
        validate_task(request.task)


        # Execute agent
        result = task_manager.execute(
            request.task
        )


        return AgentResponse(
            task_id=result["task_id"],
            status=result["status"],
            result=result.get("result"),
            error=result.get("error")
        )


    except Exception as e:

        handle_agent_error(e)