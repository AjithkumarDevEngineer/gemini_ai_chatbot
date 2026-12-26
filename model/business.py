from sqlalchemy import Column, Integer, String, Text
from config.database import Base


class Business(Base):

    __tablename__ = "business_questions"

    id = Column(Integer, primary_key=True, index=True)

    question = Column(Text, nullable=False)

    answer = Column(Text, nullable=False)