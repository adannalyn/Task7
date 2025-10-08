from fastapi import FastAPI
from .database import init_db
from .routers import notes
from .middleware import add_count_middleware, add_cors

app = FastAPI()

app.include_router(notes.router)

add_cors(app)
add_count_middleware(app)

@app.on_event("startup")
async def on_startup():
    await init_db()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)