import os
import psycopg2
from psycopg2.extras import RealDictCursor
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DATABASE_URL = os.getenv("DATABASE_URL")

class NuevoRegistro(BaseModel):
    titulo: str
    estado: str
    descripcion: str

def get_db_connection():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

@app.get("/")
def inicio():
    return {"mensaje": "API del Entorno Hibrido funcionando en la nube"}

@app.get("/api/registros")
def obtener_registros():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM registros_lab ORDER BY id DESC;")
        datos = cur.fetchall()
        cur.close()
        conn.close()
        return {"datos": datos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/registros")
def crear_registro(registro: NuevoRegistro):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO registros_lab (titulo, estado, descripcion) VALUES (%s, %s, %s) RETURNING id;",
            (registro.titulo, registro.estado, registro.descripcion)
        )
        nuevo_id = cur.fetchone()["id"]
        conn.commit()
        cur.close()
        conn.close()
        return {"mensaje": "Guardado en Neon", "id": nuevo_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
