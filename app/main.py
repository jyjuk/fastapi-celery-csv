from fastapi import FastAPI
from app.tasks import fetch_and_save_users

app = FastAPI()


@app.get("/run-task")
def run_task():
    fetch_and_save_users.delay()
    return {"message": "Task started"}
