import os

from dotenv import load_dotenv

from calc import add
from services.workflow_service import create_workflow


load_dotenv()


def main():
    print("WorkflowOS AI started")

    result = add(10, 20)
    print(result)

    message = create_workflow()
    print(message)

    workflow_name = os.getenv("WORKFLOWOS_NAME")
    print(workflow_name)


if __name__ == "__main__":
    main()