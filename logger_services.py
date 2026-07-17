import json
import os

LOG_FILE = "logs/agent_logs.json"


def save_agent_log(data: dict):

    os.makedirs("logs", exist_ok=True)

    logs = []

    if os.path.exists(LOG_FILE):
        try:
            with open(LOG_FILE, "r") as file:
                logs = json.load(file)
        except:
            logs = []

    logs.append(data)

    with open(LOG_FILE, "w") as file:
        json.dump(logs, file, indent=4)