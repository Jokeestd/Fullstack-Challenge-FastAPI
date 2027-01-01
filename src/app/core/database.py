## Initialize sqlalchemy components
from sqlalchemy import create_engine, URL, text
from sqlalchemy.orm import  sessionmaker
from app.core.config import Settings
from sqlalchemy.orm import DeclarativeBase

settings = Settings()

url_object = URL.create(
    "postgresql+psycopg",
    username=settings.db_user,
    password=settings.db_password,
    host="localhost",
    port=settings.db_port,
    database=settings.db_name,
)
engine = create_engine(url_object)

# provides a factory for session objects
SessionFactory = sessionmaker(engine)

# Session dependency for database access
def get_db():
    db = SessionFactory()
    try:
        yield db
    finally:
        db.close()

""" with SessionFactory() as db:
    yield db """


# Base class for declarative models
class Base(DeclarativeBase):
  pass

# Initialize the DB
def init_db():
    Base.metadata.create_all(engine)
