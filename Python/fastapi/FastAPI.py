from fastapi import FastAPI
from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float 

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mouse", "price": 500}
]


@app.get("/")
def home():
    return {"message": "Hello Worldd"}

@app.get("/products")
def get_products():
    return products

@app.post("/products")
def create_product(product: Product):
    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return new_product
        