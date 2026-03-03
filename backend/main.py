from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# IMPORTANT: This allows your browser to talk to your server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

inventory = {
    "serum": {"name": "La Glace Vitamin C Serum", "price": 2500, "category": "Serums"},
    "toner": {"name": "La Glace Rose Toner", "price": 1800, "category": "Toners"},
    "cleanser": {"name": "La Glace Gentle Cleanser", "price": 1500, "category": "Cleansers"}
}

@app.get("/")
def home():
    return {"status": "Active", "business": "La Glace AI Manager"}

@app.get("/check-item")
def check_item(name: str):
    item = inventory.get(name.lower())
    if item:
        return item
    return {"error": "Item not found"}