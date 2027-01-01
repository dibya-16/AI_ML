# fastAPI er sathe database connect korte ekta ORM laage.eta hocche sqlalchemy
# pip install sqlalchemy

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLALCHEMY_DATABASE_URL = 'sqlite:///./todosapp.db' # sqlite hocche mysql er moto ekta platform.eta fast and kom space ney

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={'check_same_thread': False}) # fastAPI same thread gula baar baar jaate check nah kore tai false

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()

