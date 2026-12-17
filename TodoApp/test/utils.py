from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient
from ..database import Base
from ..main import app
from ..models import Todos, Users
from ..routers.users import bcryptContext
import pytest

SQLALCHEMY_DATABASE_URL = "sqlite:///./testdb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()
        
def override_get_current_user():
    return { "id": 1, "username": "johndoetest", "user_role": "admin" }

client = TestClient(app)

@pytest.fixture
def test_todo():
    todo = Todos(id=1, title="Test Todo", description="Test Description", priority=5, complete=False, owner_id=1)
    
    db = TestingSessionLocal()
    db.add(todo)
    db.commit()
    yield todo
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()
        
@pytest.fixture
def test_user():
    user = Users(
        username="johndoetest",
        email="johndoetest@example.com",
        first_name="John",
        last_name="Doe",
        role="admin",
        hashed_password=bcryptContext.hash("test@123!"),
        phone_number="(111)-111-1111"
    )
    
    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    yield user
    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()
