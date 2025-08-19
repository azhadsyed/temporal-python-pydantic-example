import asyncio
import uuid
from datetime import datetime, timedelta
from temporalio.client import Client

from models import TaskParam
from workflow import TaskProcessingWorkflow


async def main():
    """Main function to execute the workflow."""
    # Connect to Temporal server
    client = await Client.connect(
        "localhost:7233",
        namespace="default"
    )
    
    # Create sample task parameters
    task_param = TaskParam(
        task_id=str(uuid.uuid4()),
        task_name="Data Processing Job",
        description="Process daily analytics data",
        scheduled_at=datetime.now() + timedelta(seconds=5),  # Schedule 5 seconds from now
        priority=3,
        metadata={
            "source": "analytics_db",
            "target": "data_warehouse",
            "batch_size": 1000
        }
    )
    
    print(f"Starting workflow for task: {task_param.task_name}")
    print(f"Task ID: {task_param.task_id}")
    print(f"Scheduled at: {task_param.scheduled_at}")
    print(f"Priority: {task_param.priority}")
    print("-" * 50)
    
    # Execute the workflow
    handle = await client.start_workflow(
        TaskProcessingWorkflow.run,
        task_param,
        id=f"task-workflow-{task_param.task_id}",
        task_queue="task-processing-queue",
    )
    
    print(f"Workflow started with ID: {handle.id}")
    print("Waiting for workflow to complete...")
    
    # Wait for result
    result = await handle.result()
    
    print("-" * 50)
    print("Workflow completed!")
    print(f"Result: {result}")
    
    # Test with immediate execution
    print("\n" + "=" * 50)
    print("Testing with immediate execution...")
    
    immediate_task = TaskParam(
        task_id=str(uuid.uuid4()),
        task_name="Urgent Task",
        description="Process urgent request",
        scheduled_at=datetime.now(),  # Execute immediately
        priority=1,  # High priority
        metadata={
            "type": "urgent",
            "requester": "admin"
        }
    )
    
    handle2 = await client.start_workflow(
        TaskProcessingWorkflow.run,
        immediate_task,
        id=f"task-workflow-{immediate_task.task_id}",
        task_queue="task-processing-queue",
    )
    
    print(f"Immediate workflow started with ID: {handle2.id}")
    result2 = await handle2.result()
    print(f"Result: {result2}")


if __name__ == "__main__":
    asyncio.run(main())