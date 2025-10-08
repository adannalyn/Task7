from fastapi import Request
from fastapi.middleware.cors import CORSMiddleware
import logging

logging.basicConfig(filename="requests.log", level=logging.INFO, format="%(asctime)s - IP: %(message)s")

def add_ip_middleware(app):
    @app.middleware("http")
    async def log_ip(request: Request, call_next):
        client_ip = request.client.host
        logging.info(client_ip)
        response = await call_next(request)
        return response

def add_cors(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Enable all for simplicity
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )