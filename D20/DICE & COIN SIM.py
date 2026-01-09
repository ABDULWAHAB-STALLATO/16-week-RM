import random as rd
import time
start=time.time()
# rd.seed(89)
trials=10000000
countH=0
countT=0
freq={1:0,2:0,3:0,4:0,5:0,6:0}
# lis=['H','H','H','H','H','H','H','T','T','T']
lis=['H','T']
for _ in range(trials):
    r = rd.randint(1,6)
    freq[r]+=1
    if rd.choice(lis)=='H':
        countH+=1
    else:
        countT+=1
    
# print(count1,count2,count3,count4,count5,count6)
print("Probability of Dice Rolls:")
print("Prob of 1:",freq[1]/trials)
print("Prob of 2:",freq[2]/trials)
print("Prob of 3:",freq[3]/trials)
print("Prob of 4:",freq[4]/trials)
print("Prob of 5:",freq[5]/trials)
print("Prob of 6:",freq[6]/trials)
print("\nProbability of Coin Toss:")
print("Prob of Heads:",countH/trials)
print("Prob of Tails:",countT/trials)
print("\nTime taken:",time.time()-start,"seconds")

print("\n--- Prob with bias ---\n")
countH=0
countT=0
for _ in range(trials):
    
    r=rd.random()
    if r<0.7:   #70% chance of getting heads
        countH+=1
    else:
        countT+=1
print("Prob of Heads:",countH/trials)
print("Prob of Tails:",countT/trials)
print("\nTotal Time :",time.time()-start,"seconds")