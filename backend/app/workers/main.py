from celery import Celery
from app.core.config import settings
from app.workers import file_processor

# Initialize Celery
celery_app = Celery("multimodal_worker")
celery_app.conf.broker_url = settings.REDIS_URL
celery_app.conf.result_backend = settings.REDIS_URL

# Register tasks
celery_app.register_task(file_processor.ProcessFileTask())

if __name__ == "__main__":
    celery_app.start()