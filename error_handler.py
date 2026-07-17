from fastapi import HTTPException


def validate_task(task: str):
    """
    Validate user task input.
    """

    if not task or task.strip() == "":
        raise HTTPException(
            status_code=400,
            detail={
                "status": "error",
                "message": "Task cannot be empty"
            }
        )


def handle_agent_error(error: Exception):
    """
    Convert agent errors into API-friendly responses.
    """

    raise HTTPException(
        status_code=500,
        detail={
            "status": "error",
            "message": str(error)
        }
    )