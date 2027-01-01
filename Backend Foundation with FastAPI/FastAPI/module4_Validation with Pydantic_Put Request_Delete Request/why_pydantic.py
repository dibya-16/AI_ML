def insert_student(name:str,math:int,eng:int):
    if type(math)==int and type(eng)==int:
        total=math+eng
        print(f"Total marks: {total}")
        print(type(total))

    else:
        print("Wrong Data Type")

insert_student("Rakib",30,65)            