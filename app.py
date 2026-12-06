import os
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    env = os.getenv("APP_ENV", "LOCAL")
    build = os.getenv("APP_BUILD", "0")
    return f"<h1>Demo CI/CD con Jenkins - v2 - HOLA HOLA</h1><p>Entorno: <b>{env}</b></p><p>Build: {build}</p>"


@app.route("/health")
def health():
    return {"status": "ok"}
