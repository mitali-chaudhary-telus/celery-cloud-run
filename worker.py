import os
import logging
from app.celery_app import app
import app.tasks  # Import tasks to register them

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)

if __name__ == '__main__':
    # Start the Celery worker
    app.worker_main(['worker', '--loglevel=info'])