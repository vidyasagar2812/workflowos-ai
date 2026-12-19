import os

from dotenv import load_dotenv


load_dotenv()


WORKFLOWOS_NAME = os.getenv("WORKFLOWOS_NAME")

if WORKFLOWOS_NAME is None:
    raise ValueError("WORKFLOWOS_NAME is required")