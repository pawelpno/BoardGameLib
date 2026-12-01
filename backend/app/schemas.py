from datetime import datetime

from pydantic import BaseModel


class UserCreate(BaseModel):
    email: str
    name: str
    password: str


class UserOut(BaseModel):
    id: int
    email: str
    name: str
    role: str

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    name: str


class CategoryOut(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class GameOut(BaseModel):
    id: int
    title: str
    description: str | None = None
    min_players: int
    max_players: int
    play_time: int
    categories: list[CategoryOut] = []
    available_copies: int
    all_copies: int

    model_config = {"from_attributes": True}


class RentalOut(BaseModel):
    id: int
    status: str
    reserved_at: datetime
    rented_at: datetime | None = None
    due_date: datetime | None = None
    returned_at: datetime | None = None
    game_title: str
    inventory_number: str
    user_name: str

    model_config = {"from_attributes": True}
