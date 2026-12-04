from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from pydantic import BaseModel


app = FastAPI(title="API de Pets e Tutores - Projeto Integrador")


DB_USER = "root"
DB_PASSWORD = "root"  
DB_HOST = "localhost"
DB_NAME = "aula_rest"


DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"


engine = create_engine(DATABASE_URL)


class TutorCreate(BaseModel):
   nome: str
   telefone: str


class PetCreate(BaseModel):
   nome: str
   especie: str
   tutor_id: int


@app.post("/tutores", status_code=201)
def criartutor(tutor: TutorCreate):
   with engine.begin() as conexao:
       resultado = conexao.execute(
           text("INSERT INTO tutores (nome, telefone) VALUES (:nome, :telefone)"),
           {"nome": tutor.nome, "telefone": tutor.telefone}
       )
       return {
           "id": resultado.lastrowid,
           "nome": tutor.nome,
           "telefone": tutor.telefone
       }


@app.post("/pets", status_code=201)
def criarpet(pet: PetCreate):
   with engine.begin() as conexao:
  
       tutor_existe = conexao.execute(
           text("SELECT id FROM tutores WHERE id = :id"),
           {"id": pet.tutor_id}
       ).fetchone()


       if not tutor_existe:
           raise HTTPException(status_code=404, detail="Tutor não encontrado para vincular o pet")


       resultado = conexao.execute(
           text("INSERT INTO pets (nome, especie, tutor_id) VALUES (:nome, :especie, :tutor_id)"),
           {"nome": pet.nome, "especie": pet.especie, "tutor_id": pet.tutor_id}
       )
       return {
           "id": resultado.lastrowid,
           "nome": pet.nome,
           "especie": pet.especie,
           "tutor_id": pet.tutor_id
       }

@app.get("/tutores")
def listartutores():
    with engine.connect() as conexao:
        resultado = conexao.execute(text("SELECT * FROM tutores"))
        tutores = [dict(row._mapping) for row in resultado]
        return tutores


@app.get("/tutores/{tutor_id}")
def consultartutor(tutor_id: int):
    with engine.connect() as conexao:
        resultado = conexao.execute(
            text("SELECT * FROM tutores WHERE id = :id"),
            {"id": tutor_id}
        ).fetchone()
       
        if not resultado:
            raise HTTPException(status_code=404, detail="Tutor não encontrado")
           
        return dict(resultado._mapping)


@app.get("/pets")
def listarpets():
    with engine.connect() as conexao:
        resultado = conexao.execute(text("SELECT * FROM pets"))
        pets = [dict(row._mapping) for row in resultado]
        return pets


@app.get("/pets/{pet_id}")
def consultarpet(pet_id: int):
    with engine.connect() as conexao:
        resultado = conexao.execute(
            text("SELECT * FROM pets WHERE id = :id"),
            {"id": pet_id}
        ).fetchone()
       
        if not resultado:
            raise HTTPException(status_code=404, detail="Pet não encontrado")
           
        return dict(resultado._mapping)





