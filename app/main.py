from calc import add
from services.workflow_service import create_workflow

def main():
    print("WorkflowOS AI started")
    result = add(10, 20)
    print(result)
    message=create_workflow()
    print(message)
    


if __name__ == "__main__":
    main()