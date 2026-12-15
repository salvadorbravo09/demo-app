import os
import socket

from fastapi import FastAPI

app = FastAPI(title="demo-app")

VERSION = os.getenv("APP_VERSION", "dev")


@app.get("/")
def root():
    # "pod" nos dirá quién responde cuando haya varias réplicas
    return {"app": "demo-app", "version": VERSION, "pod": socket.gethostname(),
            "message": "hola desde la 0.2.0"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/secret-check")
def secret_check():
    # Nunca devolvemos el valor, solo si existe
    return {"db_password_configured": bool(os.getenv("DB_PASSWORD"))}