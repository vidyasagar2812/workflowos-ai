from calc import add
from config import WORKFLOWOS_NAME
from services.workflow_service import create_workflow


def main():
    print("WorkflowOS AI started")

    result = add(10, 20)
    print(result)

    message = create_workflow()
    print(message)

    print(WORKFLOWOS_NAME)


if __name__ == "__main__":
    main()