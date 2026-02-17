from fastapi import FastAPI
from src.api.product_api import router as product_router
from src.api.category_api import router as category_router

app = FastAPI(title="Product Catalog Service")

app.include_router(product_router)
app.include_router(category_router)

@app.get("/health")
def health_check():
    return {"status": "UP"}
