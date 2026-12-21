from fastapi import FastAPI , Request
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
def get_one_product(product_id:int):

    product = None

    for oneproduct in products:
        if oneproduct["id"] == product_id:
            return oneproduct
    return {
        "error": f"Product with ID {product_id} not found"
    }

##Query parameter
@app.get("/greeting")
def greet(name:str , age:int):
    return f"Hello {name}! You are {age} years old. "

@app.get("/greet")
def greet(request: Request):
    query_params = dict(request.query_params)
    return {
        "greet": f"Hello {query_params.get('name')} , age {query_params.get('age')}"
    }
    