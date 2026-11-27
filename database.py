import psycopg, os
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()

URL_SUPABASE = os.getenv("NEW_PASSWORD")

def getConexion():
    conexion = psycopg.connect(URL_SUPABASE, row_factory=dict_row)
    try:
        yield conexion
    finally:
        conexion.commit()
        conexion.close()