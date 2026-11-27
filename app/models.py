from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base


# MODEL = la table dans la base de données
class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    done = Column(Boolean, default=False)
