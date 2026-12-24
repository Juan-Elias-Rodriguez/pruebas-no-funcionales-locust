"""API de ejemplo (en memoria) para practicar pruebas no funcionales.

Es una versión mínima del backend de productos: login con JWT, listado,
detalle y alta de productos. No usa base de datos real: solo sirve de
objetivo para las pruebas de Locust.
"""
import time
from itertools import count

import jwt
from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

SECRET = "clave-solo-para-pruebas"  # valor de ejemplo, no usar en producción
USERS = {"tester": "tester123"}  # usuario de prueba
app = FastAPI(title="API de productos (ejemplo)")
bearer = HTTPBearer(auto_error=False)
products = {i: {"id": i, "name": f"Producto {i}", "price": 10.0 + i} for i in range(1, 201)}
next_id = count(201)


class Login(BaseModel):
    username: str
    password: str


class ProductIn(BaseModel):
    name: str
    price: float


def current_user(cred: HTTPAuthorizationCredentials | None = Depends(bearer)):
    if cred is None:
        raise HTTPException(401, "Falta el token")
    try:
        return jwt.decode(cred.credentials, SECRET, algorithms=["HS256"])["sub"]
    except jwt.PyJWTError:
        raise HTTPException(401, "Token inválido o vencido")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/auth/login")
def login(body: Login):
    if USERS.get(body.username) != body.password:
        raise HTTPException(401, "Credenciales inválidas")
    token = jwt.encode({"sub": body.username, "exp": int(time.time()) + 1800}, SECRET, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}


@app.get("/products")
def list_products(limit: int = 20):
    return list(products.values())[: min(limit, 100)]


@app.get("/products/{pid}")
def get_product(pid: int):
    if pid not in products:
        raise HTTPException(404, "No existe")
    return products[pid]


@app.post("/products", status_code=201)
def create_product(body: ProductIn, user: str = Depends(current_user)):
    pid = next(next_id)
    products[pid] = {"id": pid, **body.model_dump()}
    return products[pid]
