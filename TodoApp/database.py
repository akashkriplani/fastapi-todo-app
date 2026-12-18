from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Uncomment this, when you want to use sqlite3 database
# SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db'

# engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False})

# Use this, when you want to use local postgresql database
# SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:12345678@localhost:5432/TodoApplicationDatabase'

# Use this, when you want to use remote postgresql database from render.com (expires on Jan 17, 2027)
SQLALCHEMY_DATABASE_URL = 'postgresql://todo_app_database_dcc5_user:w58OlAOhJAMqQy8aYZ1gDUKoh0PQXF1B@dpg-dcidmqq9lscs73ddl1b0-a/todo_app_database_dcc5'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
