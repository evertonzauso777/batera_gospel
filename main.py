from fastapi import FastAPI
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware


# Carrega variáveis de ambiente
load_dotenv()

app = FastAPI(title="API de Vídeos")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou especifique o IP do seu front-end
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_connection():
    """Cria uma conexão com o banco MySQL."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "192.168.18.43"),
        port=os.getenv("DB_PORT", 30306),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "admin"),
        database=os.getenv("DB_NAME", "batera_gospel")
    )

@app.get("/videos")
def listar_videos():
    """Retorna todos os vídeos cadastrados."""
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM videos")
        videos = cursor.fetchall()
        return {"videos": videos}
    except Error as e:
        return {"erro": str(e)}
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
