from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app = FastAPI()
@app.get("/")
def home():
    return {"message": "Hello World"}

app = FastAPI(docs_url="/docs")







# books = []

# class Book(BaseModel):
#     id : int
#     title : str
#     author : str
#     page : int
# @app.post("/newBook/")
# def new_book(book: Book):
#     books.append(book)
#     return {"return ": f"Book: {book.title}, Author: {book.author}, Page Count: {book.page} Book Added!."}
# @app.get("/bookList/")
# def book_list():
#     return {"result": f"Books: {books}"}

# @app.patch("/uptadeBook/")
# def uptade_book(id: int, newTitle: str):
#     for book in books:
#         if book.id == id:
#             book.title = newTitle
#             return {"result": f"Book uptaded!{book}" }
#         return{"result": f"Book not founded! {id}"}
    
# @app.delete("/deleteBook/")
# def remove_book(id: int):
#     for book in books:
#         if book.id == id:
#             books.remove(book)
#             return {"result": f"Book Deleted!{book}" }
#         return{"result": f"Book not founded! {id}"}
    

#-HomeWork-TASK-4
#tamamlanmis ve tamamlanmamis tapsiriqlari idare etmek ucun API
#CRUD olsun
#Tapsiriqlari yoxlamaq funksiyasi olsun\




# tasks = []

# class HomeWork(BaseModel):
    
#     title : str
#     is_done : bool
# class HomeWorkUpdate(BaseModel):
#     title: Optional[str] = None
#     is_done: Optional[bool] = None

# @app.post("/newTask/")
# def new_task(task: HomeWork):
#     tasks.append(task)

# @app.get("/list/")
# def task_list():
#     return tasks

# @app.patch("/updateTask/")
# def uptade_task()



products = []

class Product(BaseModel):
    name: str
    price: float
    stock: int

@app.post("/products/")
def create_product(product: Product):
    products.append(product)
    return {"message": f"Product '{product.name}' created succesfully."}

@app.get("/productsList/")
def list_products():
    return products

@app.patch("/uptadeProduct/")
def uptade_product(name: str, new_price: Optional[float] = None, new_stock: Optional[int] = None):
    for product in products:
        if product.name == name:
            if new_price is not None:
                product.price = new_price
            if new_stock is not None:
                product.stock = new_stock
            return {"message": f"Product '{product.name}' updated successfully."}
    return {"message": f"Product with name '{name}' not found."}
@app.delete("/deleteProduct/")
def delete_product(name: str):
    for product in products:
        if product.name == name:
            products.remove(product)
        return {"result": f"Product{product} deleted!"}
    return {"result": f"Product {product} not founded!"}
    