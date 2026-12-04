from fastapi import FastAPI, HTTPException


app = FastAPI(title="API de Pets e Tutores")


# Dados simulados
tutores_db = [
    {"id": 1, "nome": "Ana Souza", "telefone": "47999998888"},
    {"id": 2, "nome": "Carlos Silva", "telefone": "47988887777"}
]


pets_db = [
    {"id": 1, "nome": "Mel", "especie": "Cachorro", "tutor_id": 1},
    {"id": 2, "nome": "Thor", "especie": "Gato", "tutor_id": 1},
    {"id": 3, "nome": "Bolinha", "especie": "Cachorro", "tutor_id": 2}
]


#  Endpoint: Listar tutores
@app.get("/tutores")
def listartutores():
    return tutores_db


# Endpoint: Consultar tutor por ID
@app.get("/tutores/{tutor_id}")
def consultartutor(tutor_id: int):
    for tutor in tutores_db:
        if tutor["id"] == tutor_id:
            return tutor
    raise HTTPException(status_code=404, detail="Tutor não encontrado")


#  Endpoint: Listar pets
@app.get("/pets")
def listarpets():
    return pets_db


# Endpoint: Consultar pet por ID
@app.get("/pets/{pet_id}")
def consultarpet(pet_id: int):
    for pet in pets_db:
        if pet["id"] == pet_id:
            return pet
    raise HTTPException(status_code=404, detail="Pet não encontrado")
