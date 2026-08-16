from sqlalchemy import Column, Integer, String
from database import Base

class SentVacancy(Base):
    __tablename__ = "sent_vacancies"

    id = Column(Integer, primary_key=True, index=True)
    link = Column(String, unique=True, index=True)
