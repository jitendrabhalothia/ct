import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": os.getenv("MESSAGE", "Hello from Python on local K8s via Flux + GitLab CI!")}
