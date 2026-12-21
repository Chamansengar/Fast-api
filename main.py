from fastapi import FastAPI
from mockData import products

app = FastAPI()

@app.get("/")
def home():
    return "Welcome to the home page!"

@app.get("/contact")
def contact():
    return "Contact us at 8708556824"

@app.get("/products")
def get_products():
    return products

#path parameter
@app.get("/products/{product_id}")
def get_one_product():
    return products[0]