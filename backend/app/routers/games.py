from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Category, Game
from app.schemas import GameOut

router = APIRouter(prefix="/games", tags=["games"])


@router.get("/", response_model=list[GameOut])
def list_games(
    title: str | None = None,
    category_id: int | None = None,
    players: int | None = None,
    max_time: int | None = None,
    only_available: bool = False,
    db: Session = Depends(get_db),
):
    query = db.query(Game)
    if title:
        query = query.filter(Game.title.ilike("%" + title + "%"))
    if category_id:
        query = query.filter(Game.categories.any(Category.id == category_id))
    if players:
        query = query.filter(Game.min_players <= players, Game.max_players >= players)
    if max_time:
        query = query.filter(Game.play_time <= max_time)

    games = query.order_by(Game.title).all()
    if only_available:
        games = [g for g in games if g.available_copies > 0]
    return games


@router.get("/{game_id}", response_model=GameOut)
def get_game(game_id: int, db: Session = Depends(get_db)):
    game = db.get(Game, game_id)
    if game is None:
        raise HTTPException(status_code=404, detail="Nie znaleziono gry")
    return game
