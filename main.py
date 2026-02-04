from fastapi import FastAPI, Depends
from modules import product
from database import engine, SessionLocal
import database_modules
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    )

database_modules.Base.metadata.create_all(bind=engine)

def init_db():
    db = SessionLocal()
    
    if db.query(database_modules.product).first():
        return
    
    for product in product_list:
        db.add(database_modules.product(**product.model_dump()))
    db.commit()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def greet():
    return "Welcome to the FastAPI application!"

product_list = [product(id=1, name="Laptop", description="A high-end laptop", price=1500.00, quantity=10),
                product(id=2, name="Smartphone", description="A latest model smartphone", price=800.00, quantity=25),
                product(id=3, name="Headphones", description="Noise-cancelling headphones", price=200.00, quantity=50),
                product(id=4, name="Monitor", description="4K UHD Monitor", price=400.00, quantity=15),
                product(id=5, name="Keyboard", description="Mechanical keyboard", price=100.00, quantity=30),
                product(id=6, name="Mouse", description="Wireless mouse", price=50.00, quantity=40)
                ]

@app.get("/products")
def all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_modules.product).all()
    return db_products


@app.get("/products/{product_id}")
def get_product(product_id: int, db : Session = Depends(get_db)):
    db_product = db.query(database_modules.product).filter(database_modules.product.id == product_id).first()
    if db_product:
        return db_product
    return {"error": "Product not found"}

@app.post("/products")
def add_product(product: product, db : Session = Depends(get_db)):
    db.add(database_modules.product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id: int, product: product, db : Session = Depends(get_db)):
    db_product = db.query(database_modules.product).filter(database_modules.product.id == id).first()
    if db_product:
        db_product.id = product.id
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "product updated"
    else:
        return {"error": "Product not found"} 

@app.delete("/products/{id}")
def delete_product(id : int, db : Session = Depends(get_db)):
    db_product = db.query(database_modules.product).filter(database_modules.product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    else:
        return {"error": "Product Not Found"}


        