from pydantic import BaseModel

# Pour AJOUTER (POST) : le client envoie le titre
class CategoryCreate(BaseModel):
    name: str

# Pour MODIFIER (PATCH) : tout est optionnel
class CategoryUpdate(BaseModel):
    name: str | None = None

# Ce que l'API renvoie
class CategoryOut(BaseModel):
    id: int
    name: str

    # sert à permettre à Pydantic de récupérer les données directement depuis un objet Python,
    model_config = {"from_attributes": True}
