from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
import models
from models import Todos
from typing import Annotated
from database import engine, SessionLocal
from fastapi.responses import JSONResponse
from typing import Optional

app=FastAPI()


class Todo(BaseModel):
    id : int
    title : str
    description : str = Field(max_length=100)
    priority : int = Field(gt=0, lt=6)
    completed : bool




models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    # return db o likhte partam.but safe rakhar jonno try finally diye kora hoise
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]

@app.get('/')
def read_todos(db : db_dependency):
    return db.query(Todos).all()        



@app.get('/todo/{todo_id}')
def read_specific_todos(db : db_dependency, todo_id : int):
    specific_todo = db.query(Todos).filter(Todos.id == todo_id).first() # first() use korle ekbaar match korle porobortite r check korbe nah.check kora stop korbe
    if specific_todo is not None:
        return specific_todo
    else:
        raise HTTPException(status_code=404, detail='To do not found')


@app.post('/create/')
def create_todos(db : db_dependency, new_todo : Todo):
    todo_model = Todos(**new_todo.model_dump())
    db.add(todo_model)
    db.commit()
    
    return JSONResponse(status_code=201, content={'message' : 'To do created successfully'})    





















# will do it in terminal after sqlite setup just for sqlite work properly or not.amra query kore data add korte pari.but mainly CRUD operation amra fastAPI er through teh korbo.
# (base) dibya@dibyas-MacBook-Air module6 % sqlite3 todos.db
# SQLite version 3.54.1 2026-10-16 14:45:20
# Enter ".help" for usage hints.
# SQLite-3.54 todos.db-> .schema
# CREATE TABLE todos (
#         id INTEGER NOT NULL, 
#         title VARCHAR, 
#         description VARCHAR, 
#         priority INTEGER, 
#         completed BOOLEAN, 
#         PRIMARY KEY (id)
# );
# SQLite-3.54 todos.db-> insert into todos (id,title,description,priority,completed) values(101, 'Go to store','Pick up eggs',4,False);
# SQLite-3.54 todos.db-> select * from todos;
# ╭─────┬─────────────┬──────────────┬──────────┬───────────╮
# │ id  │    title    │ description  │ priority │ completed │
# ╞═════╪═════════════╪══════════════╪══════════╪═══════════╡
# │ 101 │ Go to store │ Pick up eggs │        4 │         0 │
# ╰─────┴─────────────┴──────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> .mode column
# SQLite-3.54 todos.db-> select * from todos
#                    ;-> ;
# id      title     description   priority  completed
# ---  -----------  ------------  --------  ---------
# 101  Go to store  Pick up eggs         4          0
# SQLite-3.54 todos.db-> .mode box
# SQLite-3.54 todos.db-> select * from todos
#                    ;-> ;
# ╭─────┬─────────────┬──────────────┬──────────┬───────────╮
# │ id  │    title    │ description  │ priority │ completed │
# ╞═════╪═════════════╪══════════════╪══════════╪═══════════╡
# │ 101 │ Go to store │ Pick up eggs │        4 │         0 │
# ╰─────┴─────────────┴──────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> .mode table
# SQLite-3.54 todos.db-> select * from todos;
# +-----+-------------+--------------+----------+-----------+
# | id  |    title    | description  | priority | completed |
# +-----+-------------+--------------+----------+-----------+
# | 101 | Go to store | Pick up eggs |        4 |         0 |
# +-----+-------------+--------------+----------+-----------+
# SQLite-3.54 todos.db-> .mode box
# SQLite-3.54 todos.db-> select * from todos;
# ╭─────┬─────────────┬──────────────┬──────────┬───────────╮
# │ id  │    title    │ description  │ priority │ completed │
# ╞═════╪═════════════╪══════════════╪══════════╪═══════════╡
# │ 101 │ Go to store │ Pick up eggs │        4 │         0 │
# ╰─────┴─────────────┴──────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> insert into todos (id,title,description,priority,completed) values(102, 'Make a result','About last meeting',5,False);
# SQLite-3.54 todos.db-> insert into todos (id,title,description,priority,completed) values(101, 'Water plant','Inside and outside plants',3,False);
# Error near line 15: UNIQUE constraint failed: todos.id
# SQLite-3.54 todos.db-> insert into todos (id,title,description,priority,completed) values(103, 'Water plant','Inside and outside plants',3,False);
# SQLite-3.54 todos.db-> select * from todos
#                    ;-> ;
# ╭─────┬───────────────┬───────────────────────────┬──────────┬───────────╮
# │ id  │     title     │        description        │ priority │ completed │
# ╞═════╪═══════════════╪═══════════════════════════╪══════════╪═══════════╡
# │ 101 │ Go to store   │ Pick up eggs              │        4 │         0 │
# │ 102 │ Make a result │ About last meeting        │        5 │         0 │
# │ 103 │ Water plant   │ Inside and outside plants │        3 │         0 │
# ╰─────┴───────────────┴───────────────────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> update todos set completed=True where id=101;
# SQLite-3.54 todos.db-> select * from todos;
# ╭─────┬───────────────┬───────────────────────────┬──────────┬───────────╮
# │ id  │     title     │        description        │ priority │ completed │
# ╞═════╪═══════════════╪═══════════════════════════╪══════════╪═══════════╡
# │ 101 │ Go to store   │ Pick up eggs              │        4 │         1 │
# │ 102 │ Make a result │ About last meeting        │        5 │         0 │
# │ 103 │ Water plant   │ Inside and outside plants │        3 │         0 │
# ╰─────┴───────────────┴───────────────────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> delete from todos where id=102;
# SQLite-3.54 todos.db-> select * from todos;
# ╭─────┬─────────────┬───────────────────────────┬──────────┬───────────╮
# │ id  │    title    │        description        │ priority │ completed │
# ╞═════╪═════════════╪═══════════════════════════╪══════════╪═══════════╡
# │ 101 │ Go to store │ Pick up eggs              │        4 │         1 │
# │ 103 │ Water plant │ Inside and outside plants │        3 │         0 │
# ╰─────┴─────────────┴───────────────────────────┴──────────┴───────────╯
# SQLite-3.54 todos.db-> 
