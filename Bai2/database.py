from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker

url_database = "mysql+pymysql://root:long123@localhost:3306/bai2"

engine = create_engine(url_database)


SessionLocal = sessionmaker(autoflush= False, autocommit = False , bind = engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally :
        db.close()
