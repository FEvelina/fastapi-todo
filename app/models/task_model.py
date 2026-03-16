from sqlalchemy import Column, Integer, String, Date
from database import Base

class Task(Base):
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String)
    date = Column(Date)
    points = Column(Integer)