from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    senha = Column(String, nullable=False)
    nome = Column(String, nullable=False)
    telefone = Column(String, nullable=False)
    documento = Column(String, nullable=False)
    data_nascimento = Column(String, nullable=True)
