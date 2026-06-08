from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def lire_racine():
    return {"message": "Bonjour, je suis une API"}

@app.get("/utilisateur/{nom}")
def lire_utilisateur(nom: str):
    return {"utilisateur": nom}

@app.get("/items/{item_id}")
async def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}

class User(BaseModel):
    name: str
    age: int

@app.post("/users")
def create_user(user: User):
    return {"created": user.name}