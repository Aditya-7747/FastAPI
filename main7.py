from fastapi import FastAPI

app = FastAPI()

@app.post("/create_users/")
def create_user(name: str, age: int ):
    return {
           "message": "user created",
            "data":
                {
                    "name": name,
                    "age": age
                }
            }  