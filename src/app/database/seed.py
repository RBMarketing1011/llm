"""
Database seed file - populates the database with sample data
"""
import sys
import os

# Add src to path so we can import app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from app import create_app
from app.database import db
from app.database.models import Conversation, Message, Users


def seed_database():
    """Seed the database with sample data."""
    app = create_app()
    
    with app.app_context():
        # Clear existing data
        Message.query.delete()
        Conversation.query.delete()
        Users.query.delete()
        db.session.commit()
        
        print("Seeding users...")
        users = [
            Users(email="alice@example.com"),
            Users(email="bob@example.com"),
            Users(email="charlie@example.com"),
        ]
        db.session.add_all(users)
        db.session.commit()
        print(f"  Created {len(users)} users")
        
        print("Seeding conversations...")
        conversations = [
            Conversation(),
            Conversation(),
        ]
        db.session.add_all(conversations)
        db.session.commit()
        print(f"  Created {len(conversations)} conversations")
        
        print("Seeding messages...")
        messages = [
            # Conversation 1
            Message(
                conversation_id=conversations[0].id,
                role="user",
                content="Hello, can you help me with Python?"
            ),
            Message(
                conversation_id=conversations[0].id,
                role="assistant",
                content="Of course! I'd be happy to help you with Python. What would you like to know?"
            ),
            Message(
                conversation_id=conversations[0].id,
                role="user",
                content="How do I create a list?"
            ),
            Message(
                conversation_id=conversations[0].id,
                role="assistant",
                content="You can create a list in Python using square brackets: my_list = [1, 2, 3]"
            ),
            # Conversation 2
            Message(
                conversation_id=conversations[1].id,
                role="user",
                content="What is machine learning?"
            ),
            Message(
                conversation_id=conversations[1].id,
                role="assistant",
                content="Machine learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed."
            ),
        ]
        db.session.add_all(messages)
        db.session.commit()
        print(f"  Created {len(messages)} messages")
        
        print("\nDatabase seeded successfully!")
        print(f"  Users: {Users.query.count()}")
        print(f"  Conversations: {Conversation.query.count()}")
        print(f"  Messages: {Message.query.count()}")


if __name__ == "__main__":
    seed_database()
