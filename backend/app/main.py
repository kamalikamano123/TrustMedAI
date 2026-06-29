from fastapi import FastAPI

from app.routes.prediction import router as prediction_router
from app.routes import auth
from app.routes.history import (
    router as history_router
)
app = FastAPI(
    title="TrustMedAI",
    version="1.0.0"
)

app.include_router(prediction_router)


app.include_router(auth.router)
app.include_router(history_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to TrustMedAI API"
    }