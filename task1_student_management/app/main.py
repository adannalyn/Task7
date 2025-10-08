from fastapi import FastAPI
from sqlmodel import SQLModel
from .database import init_db, engine
from .routers import students
from .auth import users_db
from .middleware import add_logging_middleware, add_cors

app = FastAPI()

app.include_router(students.router)

add_cors(app)
add_logging_middleware(app)

@app.on_event("startup")
async def on_startup():
    await init_db()

# For auth, add a login endpoint if needed, but for simplicity, assume basic auth with users.json
# Example users.json: {"admin": {"password": "secret"}}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)