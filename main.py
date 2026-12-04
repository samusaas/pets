from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text


app = FastAPI(title="API de Pets e Tutores - Projeto Integrador")


DB_USER = "root"
DB_PASSWORD = "root"  
DB_HOST = "localhost"
DB_NAME = "aula_rest"


DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"


engine = create_engine(DATABASE_URL)


@app.get("/tutores")
def listartutores():
    with engine.connect() as conexao:
        resultado = conexao.execute(text("SELECT * FROM tutores"))
        # Converte o resultado do banco em uma lista de dicionários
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





