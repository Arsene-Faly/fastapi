from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
    

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String)
    done = Column(Boolean, default=False)

    # Clé étrangère vers categories.id
    category_id = Column(Integer, ForeignKey("categories.id"))

    # Relation : une tâche appartient à une catégorie
    category = relationship("Category", back_populates="tasks")