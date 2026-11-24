from app.auth import hash_password
from app.database import SessionLocal
from app.models import Category, Copy, Game, User

GAMES = [
    ("Catan", "Budowanie osad, handel surowcami i rozbudowa dróg.", 3, 4, 90, ["Strategiczna", "Rodzinna"], 3),
    ("Carcassonne", "Układanie kafelków i rozstawianie pionków na mapie.", 2, 5, 40, ["Rodzinna"], 2),
    ("Dobble", "Szybka gra na spostrzegawczość.", 2, 8, 15, ["Imprezowa"], 2),
    ("Wsiąść do Pociągu: Europa", "Budowanie połączeń kolejowych w Europie.", 2, 5, 60, ["Rodzinna", "Strategiczna"], 2),
    ("Pandemic", "Gracze wspólnie walczą z epidemiami.", 2, 4, 45, ["Kooperacyjna"], 1),
    ("Dixit", "Gra skojarzeń z ilustrowanymi kartami.", 3, 6, 30, ["Imprezowa", "Rodzinna"], 2),
    ("Terraformacja Marsa", "Rozbudowa kolonii i zmiana klimatu Marsa.", 1, 5, 120, ["Strategiczna"], 1),
    ("Tajniacy", "Drużynowa gra słowna.", 2, 8, 15, ["Imprezowa"], 2),
]


def main():
    db = SessionLocal()
    try:
        if db.query(User).count() > 0:
            print("W bazie są już dane - pomijam")
            return

        db.add(User(
            email="pracownik@boardgamelib.pl",
            name="Pracownik Wypożyczalni",
            password_hash=hash_password("pracownik123"),
            role="pracownik",
        ))
        db.add(User(
            email="klient@boardgamelib.pl",
            name="Jan Kowalski",
            password_hash=hash_password("klient123"),
            role="klient",
        ))

        categories = {}
        number = 1
        for title, description, min_p, max_p, time, category_names, copies in GAMES:
            game = Game(title=title, description=description, min_players=min_p, max_players=max_p, play_time=time)
            for name in category_names:
                if name not in categories:
                    categories[name] = Category(name=name)
                game.categories.append(categories[name])
            for i in range(copies):
                game.copies.append(Copy(inventory_number="BGL-%04d" % number))
                number += 1
            db.add(game)

        db.commit()
        print("Dodano dane startowe")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
