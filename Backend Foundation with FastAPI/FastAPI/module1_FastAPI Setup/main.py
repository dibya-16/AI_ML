# pip install fastapi uvicorn pydantic
# to run code: uvicorn main:apps --reload (here, main hocche fail name and apps hocche app name and --reload dile next time run korar dorkar hobe nah.save diye just link ah giye refresh dilei hobe)
#  for getting documentation: main(root) link/docs example: http://127.0.0.1:8000/docs  (FastAPI documentation automatic generate kore)
from fastapi import FastAPI;
apps= FastAPI()
@apps.get("/")
def hello():
    return "Hello World!"

@apps.get("/about")
def about():
    return "Hello from about page."
