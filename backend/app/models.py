from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Table, Text
from sqlalchemy.orm import relationship

from app.database import Base

game_categories = Table(
    "game_categories",
    Base.metadata,
    Column("game_id", Integer, ForeignKey("games.id"), primary_key=True),
    Column("category_id", Integer, ForeignKey("categories.id"), primary_key=True),
)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String(100), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    password_hash = Column(String(200), nullable=False)
    role = Column(String(20), nullable=False, default="klient")
    created_at = Column(DateTime, default=datetime.now)

    rentals = relationship("Rental", back_populates="user")


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True)
    title = Column(String(150), nullable=False)
    description = Column(Text)
    min_players = Column(Integer, nullable=False)
    max_players = Column(Integer, nullable=False)
    play_time = Column(Integer, nullable=False)

    categories = relationship("Category", secondary=game_categories)
    copies = relationship("Copy", back_populates="game", cascade="all, delete-orphan")

    @property
    def available_copies(self):
        return len([c for c in self.copies if c.available])

    @property
    def all_copies(self):
        return len(self.copies)


class Copy(Base):
    __tablename__ = "copies"

    id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey("games.id"), nullable=False)
    inventory_number = Column(String(30), unique=True, nullable=False)
    condition = Column(String(50), default="dobry")
    available = Column(Boolean, default=True)

    game = relationship("Game", back_populates="copies", lazy="joined")


class Rental(Base):
    __tablename__ = "rentals"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    copy_id = Column(Integer, ForeignKey("copies.id"), nullable=False)
    status = Column(String(20), nullable=False, default="zarezerwowana")
    reserved_at = Column(DateTime, default=datetime.now)
    rented_at = Column(DateTime)
    due_date = Column(DateTime)
    returned_at = Column(DateTime)

    user = relationship("User", back_populates="rentals")
    copy = relationship("Copy", lazy="joined")

    @property
    def game_title(self):
        return self.copy.game.title

    @property
    def inventory_number(self):
        return self.copy.inventory_number

    @property
    def user_name(self):
        return self.user.name
