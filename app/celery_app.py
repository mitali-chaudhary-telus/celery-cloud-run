import os
from celery import Celery

# Configure Celery to use Google Pub/Sub
broker_url = f"gcppubsub://"

app = Celery('tasks')

# Configure Celery
app.conf.update(
    broker_url=broker_url,
    broker_transport_options={
        'project': os.environ.get('GOOGLE_CLOUD_PROJECT'),
        'topic_name': os.environ.get('PUBSUB_TOPIC'),
        'subscription_name': os.environ.get('PUBSUB_SUBSCRIPTION'),
    },
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    enable_utc=True,
    worker_prefetch_multiplier=1,
    worker_concurrency=int(os.environ.get('WORKER_CONCURRENCY', 2)),
    broker_connection_retry_on_startup=True,
)