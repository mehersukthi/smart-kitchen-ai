from fastapi import FastAPI
from app.routes import inventory

app = FastAPI(title="Smart Kitchen AI Agent")

# Register routers
app.include_router(inventory.router, prefix="/inventory", tags=["Inventory"])

@app.get("/")
async def root():
    return {"message": "Welcome to Smart Kitchen AI Agent"}