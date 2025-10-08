from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import time

def add_timing_middleware(app):
    @app.middleware("http")
    async def add_response_time(request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        return response