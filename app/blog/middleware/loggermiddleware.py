from fastapi import Request
from ..logger import logger
import time


async def logger_middleware(request :Request , call_next):
    start_time = time.time()
    logger.info("middle ware triggered")
    logger.error("error occred")
 
    response = await call_next(request)

    tottal_time = time.time() - start_time
    
    details : dict = {
        "URL" : request.url.path,
        "method" : request.method,
        "body" : request.body,
        "run_time" : tottal_time
    }
    logger.info(details)

    return response