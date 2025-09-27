from sqlalchemy import Column,String,Integer
from db import create_table,engine,Base

class Users(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key = True,index= True)
    userName=Column(String,nullable= False,unique=True)
    password = Column(String,nullable=False)



   
