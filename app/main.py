from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.best_controller import router as best_router

app = FastAPI()

app.include_router(best_router, prefix="/predict")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True, limit_concurrency=2, timeout_keep_alive=30)