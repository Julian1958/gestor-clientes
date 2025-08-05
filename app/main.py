from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import psycopg2
import os

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

def get_connection():
    return psycopg2.connect(
        dbname=os.environ.get("DB_NAME", "clientes"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", ""),
        host=os.environ.get("DB_HOST", "localhost"),
        port=os.environ.get("DB_PORT", "5432")
    )

@app.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM personas ORDER BY nombre LIMIT 50")
    personas = cur.fetchall()
    colnames = [desc[0] for desc in cur.description]
    cur.close()
    conn.close()
    return templates.TemplateResponse("inicio.html", {"request": request, "personas": personas, "columnas": colnames})