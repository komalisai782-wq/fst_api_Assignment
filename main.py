from fastapi import FastAPI

app = FastAPI()
#Question 1
@app.get("/")
def home():
    return {"message": "FastAPI server is running"}
products = [
    {"id": 1, "name": "Notebook", "price": 120, "category": "Stationery", "in_stock": True},
    {"id": 2, "name": "Pen Set", "price": 49, "category": "Stationery", "in_stock": True},
    {"id": 3, "name": "Desk Lamp", "price": 899, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Mouse", "price": 599, "category": "Electronics", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 1299, "category": "Electronics", "in_stock": True},
    {"id": 6, "name": "Keyboard", "price": 799, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 1599, "category": "Electronics", "in_stock": False}
]

@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}
#qstn 2
@app.get("/products/category/{category_name}")
def get_by_category(category_name: str):
    result = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": result, "total": len(result)}
# qstn 3
@app.get("/products/instock")
def get_instock():
    result = [p for p in products if p["in_stock"]]
    return {"products": result, "total": len(result)}
# qstn 4
@app.get("/store/summary")
def store_summary():
    total_products = len(products)
    in_stock = len([p for p in products if p["in_stock"]])
    out_of_stock = len([p for p in products if not p["in_stock"]])
    categories = list(set([p["category"] for p in products]))

    return {
        "total_products": total_products,
        "in_stock": in_stock,
        "out_of_stock": out_of_stock,
        "categories": categories
    }
# qstn 5
@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    result = [p for p in products if keyword.lower() in p["name"].lower()]
    return {
        "keyword": keyword,
        "products": result,
        "total": len(result)
    }