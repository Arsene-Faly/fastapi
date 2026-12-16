from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    category_id: int | None = None

class TaskUpdate(BaseModel):
    title: str | None = None
    done: bool | None = None
    category_id: int | None = None

class TaskOut(BaseModel):
    id: int
    title: str
    done: bool
    category_id: int | None

    model_config = {"from_attributes": True}