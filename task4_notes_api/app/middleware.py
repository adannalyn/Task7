from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import logging

logging.basicConfig(filename="request_count.log", level=logging.INFO, format="%(asctime)s - Request #%(message)s")

request_count = 0

def add_count_middleware(app):
    global request_count
    @app.middleware("http")
    async def count_requests(request: Request, call_next):
        nonlocal request_count
        request_count += 1
        logging.info(f"{request_count}")
        response = await call_next(request)
        return response

def add_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://127.0.0.1:5500"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )