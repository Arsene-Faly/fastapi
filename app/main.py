from fastapi import FastAPI

from app.database import Base, engine
from app.routers import tasks

# Crée la table au démarrage
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Mini App")

# Branche les routes des tâches
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "API en ligne"}
