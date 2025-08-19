import asyncio
import logging
from temporalio.client import Client
from temporalio.worker import Worker

from workflow import TaskProcessingWorkflow

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def main():
    """Main function to run the Temporal worker."""
    # Create client connected to localhost Temporal server
    client = await Client.connect(
        "localhost:7233",
        namespace="default"
    )
    
    logger.info("Starting Temporal worker...")
    
    # Run the worker
    worker = Worker(
        client,
        task_queue="task-processing-queue",
        workflows=[TaskProcessingWorkflow],
    )
    
    logger.info("Worker started and listening on task-queue: task-processing-queue")
    logger.info("Press Ctrl+C to stop the worker")
    
    await worker.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Worker stopped by user")