"""Create all database tables for the Health Management System."""

from app.core.database import engine, Base

# Import models so they register with SQLAlchemy metadata.
import app.models  # noqa: F401

if __name__ == "__main__":
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully.")
