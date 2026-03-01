from sqlalchemy import Column, Integer, String, Date
from app.database import Base


class Usage(Base):
    __tablename__ = "usage"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    date = Column(Date)
    count = Column(Integer, default=0)

