from flask_app.app.extensions import db
from flask_app.app.models import User

def seed_data():

    if User.query.first():
        print("DB already seeded — skipping")
        return

    users = [
        User(username="admin", password="admin123", role="admin"),
        User(username="dylan", password="password", role="user"),
        User(username="guest", password="guest", role="user"),
    ]

    db.session.add_all(users)
    db.session.commit()

    print("Seeded base users")