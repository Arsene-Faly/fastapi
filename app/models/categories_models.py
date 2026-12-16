from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import relationship
from app.database import Base

# MODEL = la table dans la base de données
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String)
    
    # Relation : une catégorie possède plusieurs tâches
    tasks = relationship("Task", back_populates="category")