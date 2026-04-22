from app import create_app, db
from app.models.user import User
from app.models.note import Note
from faker import Faker
import random

fake = Faker()

def seed_data():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        users = []
        for _ in range(5):
            user = User(username=fake.user_name(), email=fake.email())
            user.set_password('password123')
            db.session.add(user)
            users.append(user)
        db.session.commit()

        categories = ['work', 'personal', 'ideas', 'reminders', 'journal']
        moods = ['happy', 'neutral', 'sad', 'excited', 'tired']
        for user in users:
            for _ in range(random.randint(5, 15)):
                note = Note(
                    title=fake.sentence(nb_words=5),
                    content=fake.paragraph(nb_sentences=3),
                    category=random.choice(categories),
                    mood=random.choice(moods),
                    is_archived=random.choice([True, False]),
                    user_id=user.id
                )
                db.session.add(note)
        db.session.commit()

        print(f"Seeded {len(users)} users and {Note.query.count()} notes")

if __name__ == '__main__':
    seed_data()