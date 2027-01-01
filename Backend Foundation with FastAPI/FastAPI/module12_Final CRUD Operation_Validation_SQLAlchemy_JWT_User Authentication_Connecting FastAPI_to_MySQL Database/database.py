# fastAPI er sathe database connect korte ekta ORM(Object-Relational Mapper or Mapping) laage.eta hocche sqlalchemy
# pip install sqlalchemy
# SQLite Database use for small or medium project whereas MYSQL and PostgreSQL Databse use for large project
# pip insatll pymysql (use to connect with MySQL)
# amra http://127.0.0.1:8000/docs FastAPI docs(fastAPI-Swagger UI) ah data handle kori..but eta amra Postman diyeu korte pari. and Postman diye API test o kora jay

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:Dibya6134@127.0.0.1:3306/ToDoApplicationDatabase'

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

