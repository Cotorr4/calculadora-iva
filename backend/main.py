from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import mysql.connector
import os
from datetime import datetime
from typing import Optional

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql-miniapps"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", "miniapps2025"),
        database=os.getenv("DB_NAME", "calculadora_iva_db")
    )

class CalculoIVA(BaseModel):
    monto_neto: float
    descripcion: Optional[str] = None

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

@app.get("/api/calculos")
def obtener_calculos():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM calculos ORDER BY fecha DESC LIMIT 50")
        calculos = cursor.fetchall()
        cursor.close()
        conn.close()
        
        for calculo in calculos:
            if isinstance(calculo.get('fecha'), datetime):
                calculo['fecha'] = calculo['fecha'].strftime('%Y-%m-%d %H:%M:%S')
        
        return {"calculos": calculos}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/calcular")
def calcular_iva(calculo: CalculoIVA):
    try:
        iva = round(calculo.monto_neto * 0.19, 2)
        monto_total = round(calculo.monto_neto + iva, 2)
        
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO calculos (monto_neto, iva, monto_total, descripcion) VALUES (%s, %s, %s, %s)",
            (calculo.monto_neto, iva, monto_total, calculo.descripcion)
        )
        conn.commit()
        calculo_id = cursor.lastrowid
        cursor.close()
        conn.close()
        
        return {
            "id": calculo_id,
            "monto_neto": calculo.monto_neto,
            "iva": iva,
            "monto_total": monto_total,
            "descripcion": calculo.descripcion
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/estadisticas")
def obtener_estadisticas():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                COUNT(*) as total_calculos,
                SUM(monto_neto) as suma_neto,
                SUM(iva) as suma_iva,
                SUM(monto_total) as suma_total,
                AVG(monto_neto) as promedio_neto
            FROM calculos
        """)
        stats = cursor.fetchone()
        cursor.close()
        conn.close()
        
        return {
            "total_calculos": stats['total_calculos'] or 0,
            "suma_neto": round(float(stats['suma_neto'] or 0), 2),
            "suma_iva": round(float(stats['suma_iva'] or 0), 2),
            "suma_total": round(float(stats['suma_total'] or 0), 2),
            "promedio_neto": round(float(stats['promedio_neto'] or 0), 2)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
