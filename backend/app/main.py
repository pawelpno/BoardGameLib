from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, categories, games, rentals

app = FastAPI(title="BoardGameLib API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(games.router)
app.include_router(categories.router)
app.include_router(rentals.router)


@app.get("/")
def root():
    return {"message": "BoardGameLib API działa"}
