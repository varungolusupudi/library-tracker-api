from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/book")
async def add_book(book):
    pass

@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return {"item_id": item_id}