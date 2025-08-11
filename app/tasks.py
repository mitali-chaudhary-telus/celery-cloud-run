import time
import logging
from .celery_app import app

logger = logging.getLogger(__name__)

@app.task(name='sample_task')
def sample_task(task_id, duration=10):
    """
    A sample task that simulates work by sleeping for a specified duration.
    
    Args:
        task_id: A unique identifier for the task
        duration: How long the task should run in seconds
    """
    logger.info(f"Starting task {task_id}")
    logger.info(f"This task will run for {duration} seconds")
    
    # Simulate work
    for i in range(duration):
        logger.info(f"Task {task_id}: Working... {i+1}/{duration}")
        time.sleep(1)
    
    logger.info(f"Task {task_id} completed successfully")
    return {"task_id": task_id, "status": "completed", "duration": duration}

@app.task(name='process_data')
def process_data(data):
    """
    Process some data.
    
    Args:
        data: The data to process
    """
    logger.info(f"Processing data: {data}")
    # Simulate processing
    time.sleep(5)
    result = f"Processed: {data}"
    logger.info(f"Data processing complete: {result}")
    return result