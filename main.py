from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome FastAPI"}

@app.get("/about")
def about():
    return("welcome to ecommerce")

@app.get("/Frontend")
def Frontend():
    return("introduce some basic rule")


@app.get("/Backend")
def Backend():
    return("basic guide about Backend")