from datetime import datetime
def get_time():
    return datetime.now().strftime('%A %d %B %Y %H:%M:%S')
with open("log.txt", "a") as f:
    f.write(f" Program Start AT: {get_time()}\n")
    f.write(f" Date and Time: {datetime.now().strftime('%A %d %B %Y %H:%M:%S')}  :) New log entry added.\n")
    print("New log entry added to log.txt")
with open("log.txt","r") as f:
    for line in f:
        print(line.strip())
with open("log.txt","a") as f:
    f.write(f" Program End AT: {get_time()}\n")
    f.write("-"*40+"\n")
    print("Log ended.")













# with open("log.txt", "w") as file:
#     file.write("Logger initialized.\n")
#     print("Logger initialized and written to log.txt")
# with open("log.txt", "a") as file:
#     file.write("This is a new line.\n")
#     file.write("This is a new line.\n")
#     file.write("This is a new line.\n")
#     print("3 Log entries added to log.txt")    
# with open("log.txt", "r") as file:
#     content = file.read()
#     print("Log file content:")
#     print(content)
#     print("Characters:",len(content))
#     for line in content.splitlines():
#         if len(line)>10:
#             print(line.strip())
# with open("record.csv","w") as file:
#     file.write("Name,Age,Occupation\n")
#     file.write("Alice,30,Engineer\n")
#     file.write("Bob,25,Designer\n")
#     file.write("Charlie,35,Teacher\n")
#     print("CSV file record.csv created with sample data.")
# with open("record.csv","r") as file:
#     print("CSV file content:")
#     for line in file:
#         print(" ".join(line.strip().split(",")))     
           
            
    