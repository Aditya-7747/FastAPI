from fastapi import FastAPI

app = FastAPI()

@app.get("/users/")
def get_user(name: str=None, price:int = 0 ):
    return {"Name": name, "price": price}  