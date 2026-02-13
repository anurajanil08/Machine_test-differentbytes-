
from database import Base
from sqlalchemy import Column,String

class user_data(Base):
  __tablename__="user_data"
  name = Column(String ,primary_key=True,index=True)
  email = Column(String)
  message = Column(String)
