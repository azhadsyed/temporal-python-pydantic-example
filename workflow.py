from temporalio import workflow

from models import TaskParam


@workflow.defn(name="TaskProcessingWorkflow")
class TaskProcessingWorkflow:
    """Workflow that processes a task with datetime parameter."""
    
    @workflow.run
    async def run(self, task_param: TaskParam) -> dict:
        """Execute the workflow with the provided task parameters."""
        return {"message": "Hello, World!"}