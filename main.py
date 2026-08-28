""" from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}



from pydantic import BaseModel

class Nombre(BaseModel):
    name: str
app = FastAPI()

@app.post("/nombre")
def recibirNombre(nombre: Nombre):
    return nombre """

#crear un endpoint de tipo pos que reciba un producto y otro de tipo get que devuelva
#la lista de producto y guardalo en memoria como minimo 3 campos 

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI

productos = []

class Producto(BaseModel):
    nombre: str
    precio: float
    stock: int

@app.post("/productos")
def crear_producto(producto : Producto):
    productos.append(producto)
    return{
        "mensaje": "producto agregado",
        "producto": producto 
    }
@app.get("/productos")
def listar_productos():
    return productos
