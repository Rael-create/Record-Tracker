from multiprocessing import allow_connection_pickling

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import SessionLocal, engine
import database_models
from sqlalchemy.orm import Session


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]


)


database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Welcome to Rael Trac!"

products = [
    Product(id=1, name="Laptop", description="A high-performance laptop", price=30000, quantity=10),
    Product(id=2, name="Smartphone", description="A latest model smartphone", price=25000, quantity=20),
    Product(id=3, name="Headphones", description="Noise-cancelling headphones", price=500, quantity=15),
    Product(id=4, name="Table", description="A sturdy wooden table", price=1500, quantity=5)
]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def innit_db():
    db = SessionLocal()
    count = db.query(database_models.Product).count

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

innit_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products



@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product =db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        return db_product
    return {"message": "Product not found"}


@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return "Product added successfully"


@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):
    db_product =db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
    else:
        return "Product not found"
    return "Product updated successfully"


@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product =db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        return "Product not found"
    return "Product deleted successfully"

    

