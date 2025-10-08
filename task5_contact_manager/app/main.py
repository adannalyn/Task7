from fastapi import FastAPI
from .database import init_db
from .routers import contacts
from .auth import create_access_token
from .middleware import add_ip_middleware, add_cors

app = FastAPI()

app.include_router(contacts.router)

add_cors(app)
add_ip_middleware(app)

@app.post("/token")
async def login(username: str, password: str):
    if username == "user" and password == "pass":
        token = create_access_token(data={"sub": username})
        return {"access_token": token}
    return {"error": "Invalid"}

@app.on_event("startup")
async def on_startup():
    await init_db()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)