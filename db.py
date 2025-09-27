from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker


engine = create_engine("postgresql://postgres:postgres@localhost:5432/users")
Base = declarative_base()

LocalSesssion = sessionmaker(autocommit=False , autoflush= False,bind=engine)

def get_db():
    db = LocalSesssion()
    try:
        yield db
    finally:
        db.close()

def create_table():
    Base.metadata.create_all(bind = engine)
