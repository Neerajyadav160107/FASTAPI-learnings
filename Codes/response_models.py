from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name : str 
    age : int 
    password : str

class UserResponse(BaseModel):
    name : str 
    age : int 

@app.get("/user", response_model=UserResponse)
def get_user() :
    return {
        "name" : "SURAJ",
        "age"  : 21 ,
        "password" : "1234567890" ,

        "name" : "Neeraj" ,
        "age"  :  19,
        "password" : "123456789",
    }