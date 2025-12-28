import storage
def add_stud(new_student:dict):
    data=storage.load_data()
    data.append(new_student)
    storage.save_data(data)
def view():
    data=storage.load_data()
    for s in data:
        for key, value in s.items():
            print(f"{key}: {value}")
        print("-"*20)         
    print("*"*40)        
def search(key1):
    data=storage.load_data()
    for s in data:
        if s["student_id"]==key1:
            return True
    return False     
def delete(key1):
    data1=storage.load_data()
    data2=[student for student in data1 if student["student_id"] != key1]    
    storage.save_data(data2)
        