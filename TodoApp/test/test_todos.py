from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from starlette import status
from ..database import Base
from ..main import app
from ..routers.todos import get_db
from ..routers.auth import get_current_user
from fastapi.testclient import TestClient
import pytest
from ..models import Todos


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
    return { "id": 1, "username": "johndoe", "user_role": "admin" }

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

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

def test_read_all_authenticated(test_todo):
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == [{"id": 1, "title": "Test Todo", "description": "Test Description", "priority": 5, "complete": False, "owner_id": 1}]
    
def test_read_one_authenticated(test_todo):
    response = client.get("/todo/1")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"id": 1, "title": "Test Todo", "description": "Test Description", "priority": 5, "complete": False, "owner_id": 1}
    
def test_read_one_not_found(test_todo):
    response = client.get("/todo/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found."}
    
def test_create_todo(test_todo):
    request_data = {
        "title": "New Todo",
        "description": "New Description",
        "priority": 3,
        "complete": False
    }
    response = client.post("/todo/", json=request_data)
    assert response.status_code == status.HTTP_201_CREATED
    
    db = TestingSessionLocal()
    # Check for id 2 since we are inserting todo with id 1 from test_todo
    model = db.query(Todos).filter(Todos.id == 2).first()

    assert model is not None
    assert model.title == "New Todo"
    assert model.description == "New Description"
    assert model.priority == 3
    assert model.complete == False
    assert model.owner_id == 1
    
def test_update_todo(test_todo):
    request_data = {
        "title": "Updated Todo",
        "description": "Updated Description",
        "priority": 4,
        "complete": True
    }
    response = client.put("/todo/1", json=request_data)
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is not None
    assert model.title == "Updated Todo"
    assert model.description == "Updated Description"
    assert model.priority == 4
    assert model.complete == True
    assert model.owner_id == 1

def test_update_todo_not_found(test_todo):
    request_data = {
        "title": "Updated Todo",
        "description": "Updated Description",
        "priority": 4,
        "complete": True
    }
    response = client.put("/todo/999", json=request_data)
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found."}
    
def test_delete_todo(test_todo):
    response = client.delete("/todo/1")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    db = TestingSessionLocal()
    model = db.query(Todos).filter(Todos.id == 1).first()
    assert model is None

def test_delete_todo_not_found(test_todo):
    response = client.delete("/todo/999")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": "Todo not found."}