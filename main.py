from dataBase import dataBase
from fastapi import FastAPI

#    id: int
#    name: str
#    attack: int
#    life: int = 100
#    type: str

app = FastAPI()

@app.get("/showallpokemons")
def allpokemons():
    return dataBase

@app.get("/showonepokemon")
def pokemon(name):

    for i in dataBase:
        if i.name == name:
            return i
        
@app.get("pokemon/attack")
def busqueda_ataque():

    for i in dataBase:

