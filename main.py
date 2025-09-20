from celery_example import ping_api1, ping_api2
from decouple import config

if __name__=="__main__":
    ping_api1.delay(url=config("API1"))
    ping_api2.delay(url=config("API2"))