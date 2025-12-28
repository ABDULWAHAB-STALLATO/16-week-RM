# ASKING USER TO GUESS A NUMBER BETWEEN A RANGE WITH MAXIMUM 10 ATTEMPTS

import random
lowest_in_range=int(input("Enter the lowest number in the range: "))
highest_in_range=int(input("Enter the highest number in the range: "))  
random_number=random.randint(lowest_in_range,highest_in_range)
count=0
print("You have 10 gusses: ")
while(count<10):
    guess=int(input(f"Guess Num {count+1}: "))
    if guess==random_number:
        print(f"Your Guess is Right, Num was :{guess}!")
        break
    elif guess<random_number:
        print("Your Guess is Low.")
    else:
           print("Your Guess is High.")
    count+=1       
if(count==10):
    print("!You were Unable to guess Num was:",random_number)
    
        


# sum=0
# for i in range(1,100):
#     if i==50:
#         continue
#     sum+=i  
    
# print("The sum is:",sum)

# for i in range(6):
#     for j in range(i):
#         print("*",end="")
#     print()
    

# while(True):
#     password = input("Enter the password: ").strip()
#     if password == "python123":
#         break
