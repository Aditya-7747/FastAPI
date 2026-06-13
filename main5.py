from fastapi import FastAPI

app = FastAPI()

@app.get("/users/")
def get_user(name: str=None, price:int = None ):
    return {"Name": name, "price": price}