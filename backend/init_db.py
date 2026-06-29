from app.database.database import engine
from app.database.base import Base

# Import models so SQLAlchemy knows about them
from app.database.models import User

Base.metadata.create_all(bind=engine)

print("Database initialized successfully!")