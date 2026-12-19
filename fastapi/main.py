from fastapi import FastAPI
from db import *


app = FastAPI()


@app.post("/create_user")
def _(username, password):
    create_user(username, password)
    return "created"


@app.post("/read_user")
def _():
    result = read_user()
    return result


@app.post("/update_user")
def _(id, username, password):
    update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
def _(id):
    delete_user(id)
    return "deleted"


