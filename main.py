from fastapi import FastAPI, Depends
from models import Product
from database import session, engine
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
     CORSMiddleware,
     allow_origins=["http://localhost:3000"],
     allow_methods=["*"] #here star means all the methods
)

database_models.Base.metadata.create_all(bind=engine)


@app.get("/")
def greet():
    return "Welcome to the Dashboard"

products = [
    Product(id=1, name="Phone", description="A smartphone", price=3223, quantity=23),
    Product(id=2, name="Laptop", description="A laptop", price=31113, quantity=3),
    Product(id=3, name="Pen", description="A Pen", price=11113, quantity=3),
    Product(id=4, name="Table", description="A Table", price=3536, quantity=3)
]

# Dependency Injection 
def get_db():
     db = session()
     try:
          yield db
     finally:
          db.close()     


# Initialize the Data

def init_db():
     db = session()

     count = db.query(database_models.Product).count
     if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        
        db.commit()
init_db()


@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):

    db_products = db.query(database_models.Product).all()
    return db_products


@app.get("/product/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
        db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
        if db_product:
             return db_product
        return "Product Not Found"


# To add a Product we use post method which is used to create a product
@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
     db.add(database_models.Product(**product.model_dump()))
     db.commit()
     return product

# To Update the Product

@app.put("/products/{id}")
def update_product(id:int, product: Product, db: Session = Depends(get_db)):
     db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
     if db_product:
          db_product.name = product.name
          db_product.description = product.description
          db_product.price = product.price
          db_product.quantity = product.quantity
          db.commit() # db.commit will save in database
          return "Product Updated"  
     else:
          return "No Product Found"
# To delete the product

@app.delete("/products/{id}")
def delete_product(id:int,  db: Session = Depends(get_db)):
     db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
     if db_product:
           db.delete(db_product)
           db.commit()
     else:
          return "Product not found"