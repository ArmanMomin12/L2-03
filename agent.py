from llm_services import get_llm_response


class AIAgent:
    """
    AI Agent responsible for task execution.
    """

    def __init__(self):
        self.name = "General AI Agent"


    def create_prompt(self, task: str) -> str:
        """
        Convert user task into an effective LLM prompt.
        """

        prompt = f"""
You are an AI assistant.

Your task is:
{task}

Provide a clear and helpful response.
"""

        return prompt


    def execute_task(self, task: str) -> str:
        """
        Execute user task using LLM.
        """

        prompt = self.create_prompt(task)

        response = get_llm_response(prompt)

        return response



# Testing
if __name__ == "__main__":

    agent = AIAgent()

    result = agent.execute_task(
        "Explain Deep Learning in simple words."
    )

    print(result)