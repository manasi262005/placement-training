from fastapi import FastAPI, HTTPException
from schemas import ProductCreate, ProductUpdate
from database import supabase

app = FastAPI(title="Product API")

# https://localhost:8000/products

@app.get("/")
def home():
    return {"message": " Product API is running"}

'''
get: fetch all products
post: create a new product
put: update an existing product
delete: delete a product

'''

@app.post("/products")
def create_product(product: ProductCreate):
    if not supabase:
        raise HTTPException(status_code=500, detail="Supabase not configured")
    response = supabase.table("products").insert(product.model_dump()).execute()
    return {
        "message": "Product created successfully",
        "data": response.data
    }

@app.get("/allproducts")
def get_all_products():
    
    response = supabase.table("products").select("*").execute()
    return {
        "message": "All products fetched successfully",
        "data": response.data
    }