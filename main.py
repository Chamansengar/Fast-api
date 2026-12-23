from fastapi import FastAPI , Request
from mockData import products
from dtos import productDTO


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


## Http methods get put post delete patch

## POST method 

@app.post("/create_product")
def add_product(product_data: productDTO):

    product_data = product_data.model_dump()
    print(product_data)
    products.append(product_data)
    return {"message": "Product added successfully","data": product_data}

## put method
@app.put("/update_product/{product_id}")
def update_product(product_id:int , product_data:productDTO):

    for index , oneproduct in enumerate(products):
        if oneproduct["id"] == product_id:
            products[index] = product_data.model_dump()
            return {"message": "Product updated successfully","data": product_data}
    return {"message": "Product not found","data": product_data}

@app.delete("/delete_product/{product_id}")
def delete_product(product_id:int):
    for index , oneproduct in enumerate(products):
        if oneproduct["id"] == product_id:
            deleted_product = products.pop(index)
            return {"message": "Product deleted successfully","data": deleted_product}
    return {"message": "Product not found","data": deleted_product}