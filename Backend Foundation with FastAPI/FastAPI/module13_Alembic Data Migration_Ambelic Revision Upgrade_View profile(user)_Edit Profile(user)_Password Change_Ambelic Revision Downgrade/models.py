
from database import Base
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey

class Todos(Base):

    __tablename__ = 'todos'

    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    priority = Column(Integer)
    completed = Column(Boolean, default=False)
    owner_id = Column(Integer, ForeignKey("users.id"))


class Users(Base):

    __tablename__ = 'users'
    # eikhane j naam gula disi id, email. PostGreSQL or MYSQL ah connect korte oikhane table create korte same name diteh hobe
    id = Column(Integer, primary_key=True, index=True) #index true dile id automatic create hobe.id diteh hobe nah
    email = Column(String, unique=True)
    username = Column(String, unique=True)
    firstname = Column(String)
    lastname = Column(String)
    hash_password = Column(String)
    is_active = Column(Boolean, default=True)
    role = Column(String)
    phone_number=Column(String)

    
