from celery import Celery
from app.utils import fetch_users, save_to_csv

celery_app = Celery("tasks", broker="redis://redis:6379/0")


@celery_app.task
def fetch_and_save_users():
    users = fetch_users()
    save_to_csv(users=users)
