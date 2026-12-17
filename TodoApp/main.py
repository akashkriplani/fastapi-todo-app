from fastapi import FastAPI, Request, status
from fastapi.responses import RedirectResponse
from .routers import auth, todos, admin, users
from .models import Base
from .database import engine
from fastapi.staticfiles import StaticFiles

app = FastAPI()

Base.metadata.create_all(bind=engine)
app.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")

@app.get('/')
def home(request: Request):
    return RedirectResponse(url="/todos/todo-page", status_code=status.HTTP_302_FOUND)

@app.get('/healthy')
def healthy():
    return {"status": "healthy"}

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
app.include_router(users.router)