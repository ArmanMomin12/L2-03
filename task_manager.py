import uuid
from datetime import datetime

from agent import AIAgent
from logger_service import save_agent_log


class TaskManager:
    """
    Handles AI Agent task lifecycle.
    """

    def __init__(self):
        self.agent = AIAgent()


    def create_task_id(self):
        """
        Generate unique task ID.
        """

        return str(uuid.uuid4())


    def execute(self, task: str):
        """
        Execute task and manage lifecycle.
        """

        task_id = self.create_task_id()

        start_time = datetime.now()


        try:
            # Task started
            result = self.agent.execute_task(task)

            end_time = datetime.now()


            log_data = {
                "task_id": task_id,
                "task": task,
                "status": "completed",
                "result": result,
                "started_at": str(start_time),
                "completed_at": str(end_time)
            }


            # Save successful execution log
            save_agent_log(log_data)


            return log_data


        except Exception as e:

            log_data = {
                "task_id": task_id,
                "task": task,
                "status": "failed",
                "error": str(e)
            }


            # Save failed execution log
            save_agent_log(log_data)


            return log_data



# Testing
if __name__ == "__main__":

    manager = TaskManager()

    response = manager.execute(
        "Explain REST API in simple words."
    )

    print(response)