from pydantic import BaseModel

# Pour AJOUTER (POST) : le client envoie le titre
class TaskCreate(BaseModel):
    title: str

# Pour MODIFIER (PATCH) : tout est optionnel
class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None

# Ce que l'API renvoie
class TaskOut(BaseModel):
    id: int
    title: str
    done: bool

    # sert à permettre à Pydantic de récupérer les données directement depuis un objet Python,
    model_config = {"from_attributes": True}
