from celery import Celery
from decouple import config
from datetime import datetime
import requests

app = Celery('celery_example', 
             broker=config("REDIS_BROKER"),
             result_backend=config("REDIS_RESULT"))

@app.task
def ping_api1(url:str):

    response = requests.get(url)
    print(f"[{datetime.now()}] Status: {response.status_code}")

    ping_api1.apply_async(args=[url], countdown=20)

@app.task
def ping_api2(url:str):

    response = requests.get(url)
    print(f"[{datetime.now()}] Status: {response.status_code}")

    ping_api2.apply_async(args=[url], countdown=10)