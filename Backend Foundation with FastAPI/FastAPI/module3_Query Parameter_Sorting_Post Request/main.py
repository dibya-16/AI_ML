from fastapi import FastAPI, Path, HTTPException, Query, Body
import json
from fastapi.responses import JSONResponse


app= FastAPI()


def load_data():
    with open("students.json","r") as f:
        data=json.load(f)
    return data   


def save_data(data):
    with open("students.json","w") as f:
        json.dump(data,f)
    

@app.get("/")
def hello():
    return "Student Management System API"

@app.get("/about")
def about():
    return "A fully functional API to manage our student records"

@app.get("/view")
def view_students():
    data=load_data()
    return data

@app.get("/view/{student_id}") #eikhan theke studnet id tah view_student_by_id function ah dewa hoise
def view_student_by_id(student_id:str= Path(...,description="Student id of the Student",example="S001")):
    data= load_data()

    if student_id in data:
        return data[student_id]
    else:
        raise HTTPException(status_code=404,detail="Student not found.") 


    

@app.get("/sort") 
def view_sorted_students(sorted_by:str= Query(...,description="Sort on the basis on age, roll, class, marks"), order:str=Query('asc',description="choose order: asc or desc")):
    # (...) means required data. and order er khetre asc dewa means by default asc order thakbe jodi parameter nah dei

    #http://127.0.0.1:8000/sort?sorted_by=Math marks
    #http://127.0.0.1:8000/sort?sorted_by=Math marks&order=desc

    valid_fields=["age", "class", "roll", "Math marks", "English marks","Science marks"]
    if sorted_by not in valid_fields:
        raise HTTPException(status_code=404,detail=f"Invalid field. Select from {valid_fields}")

    if order not in ["asc","desc"]:
        raise HTTPException(status_code=404,detail=f"Choose between asc or desc")


    data= load_data()

    if order=="asc": 
        sorted_data=list(data.values()) # dictionary theke list ah convert korlam. eteh sort kora easy hoy
        sorted_data.sort(key=lambda x:x[sorted_by])
        return sorted_data
    else:
         sorted_data=list(data.values()) # dictionary theke list ah convert korlam. eteh sort kora easy hoy
         sorted_data.sort(key=lambda x:x[sorted_by],reverse=True) # reverse true means desc order ah sort hobe
         return sorted_data


@app.post("/create")
def create_student(student: dict=Body()):
    data=load_data()

    #database format maintain
    student_id=student["id"] # student["id"]="S115"
    data[student_id]=student # data[student_id]=data["S115"]
    del data[student_id]["id"]

    save_data(data)

    return "Successfully student created"


    





    
    
