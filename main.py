from fastapi import FastAPI
from routers import weather_router

app = FastAPI(title="Weather Info API")

# Include router
app.include_router(weather_router.router)

@app.get("/")
def home():
    return {"message": "🌦️ Welcome to the Weather Info API"}
