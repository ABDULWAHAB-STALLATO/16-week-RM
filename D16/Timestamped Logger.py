# Daily Workout Logger
import datetime as dt
import random as rd
import math as mt

motivation=["Yomolopo!","ZAZA!", "JUJU!", "LALA!", "HURRRRR!"]
activity=input("Enter the activity you did today: ")
duration=input("Enter the duration (in minutes): ")

with open("workout.txt", "a") as f:
    f.write(f"{dt.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}- Activity: {activity}, Duration: {duration}mins , Calories Burned: {mt.ceil(mt.sqrt(rd.randint(1000,10000)))},Motivation: {rd.choice(motivation)}\n") 
    



# from datetime import date,time,datetime,timedelta
# now = datetime.now()
# print(type(now))
# delta = timedelta(days=250, hours=3)
# future = now + delta
# past = now - delta
# print(future)
# print(past)

# # print(datetime.now().year)
# # print(datetime.now().month)
# # print(datetime.now().day)
# # print(datetime.now().hour)
# # print(datetime.now().minute)
# # print(datetime.now().second)
# # print(datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
# # dt_str = "2026-01-02 12:34:56"
# # dt_obj = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
# # print(dt_obj)
# # print(date.today())
# # dt = datetime(2023, 12, 31, 23, 59, 59)
# # print(dt)












# # import random

# # # Random float between 0 and 1
# # print(random.random())

# # # Random integer in a range (inclusive)
# # print(random.randint(1, 10))

# # # Random choice from list
# # fruits = ['apple', 'banana', 'cherry']
# # print(random.choice(fruits))

# # # Random shuffle of list
# # random.shuffle(fruits)
# # print(fruits)

# # # Random sample without replacement
# # print(random.sample(fruits, 2))

# # # Seed for reproducibility     , also  tell the starting point for random number generation
# # random.seed(22)
# # print(random.randint(1, 100))  # Will always give same number








# # # import random as rd
# # # print(rd.randint(1, 200))
# # # print(rd.random())               # 0.0 to 1.0
# # # print(rd.choice([1, 2, 3, 4, 5]))



# # # import math as mt

# # # # print(math.factorial(3))
# # # # print(math.floor(3.7))
# # # # print(math.gcd(48, 180))
# # # # print(math.isqrt(10))
# # # # print(math.perm(5, 3))
# # # # print(math.prod([1, 2, 3, 4]))
# # # # print(math.dist([1, 2], [4, 6]))
# # # # print(math.comb(5, 2))
# # # # print(math.cos(math.pi / 4))
# # # print(mt.sin(mt.pi / 2))
# # # print(mt.tan(mt.pi / 2))
# # # print(mt.log2(8))
# # # print(mt.log10(1000))
# # # print(mt.sqrt(16))