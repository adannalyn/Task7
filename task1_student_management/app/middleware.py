from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import logging

logging.basicConfig(filename="students.log", level=logging.INFO, format="%(asctime)s - %(message)s")

def add_logging_middleware(app):
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        logging.info(f"Request: {request.method} {request.url}")
        response = await call_next(request)
        logging.info(f"Response status: {response.status_code}")
        return response

def add_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )