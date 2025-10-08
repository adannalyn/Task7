from fastapi import FastAPI
from .database import init_db
from .routers import products, cart, users
from .middleware import add_timing_middleware

app = FastAPI()

app.include_router(products.router)
app.include_router(cart.router)
app.include_router(users.router)

add_timing_middleware(app)

@app.on_event("startup")
async def on_startup():
    await init_db()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)