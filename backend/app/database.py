from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.config import settings

# For Psycopg 3, the driver name in the connection string is 'postgresql+psycopg'
# Ensure your .env string starts with this or let's adapt it here programmatically
db_url = settings.DATABASE_URL
if db_url.startswith("postgresql://"):
    db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)

# Create the core engine instance
engine = create_engine(
    db_url,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True
)

# Create a session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Declarative base class for models
Base = declarative_base()

# Dependency provider function for FastAPI
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()