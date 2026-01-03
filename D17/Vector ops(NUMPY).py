#Vectorized Sensor Data Analyzer    ->numpy is really imp
import numpy as np
import time

main_Start=time.time()
readings=np.random.uniform(-10,40,size=1000)  #1000 random float values between -10 and 40
print(readings.shape)
print(readings.ndim)
print(readings.dtype)
print(readings[0:11])
print(readings.min())
print(readings.max())
readings_norm=(readings-readings.min())/(readings.max()-readings.min())
print(type(readings_norm))
above_30_mask= readings>30
below_0_mask= readings<0
above_30=readings[above_30_mask]
below_0=readings[below_0_mask]
print(np.count_nonzero(above_30))
print(np.count_nonzero(below_0))
print(above_30[0:5])  #print(readings[above_30_mask][0:5])
print(below_0[0:5])
readings=readings-1.5  #calibration offset


# Task 7 — Final Reflection (MANDATORY)

# Write 3–5 bullet points answering:

# Why vectorization is faster->bcz it is c backed and optimized

# Where loops might still be useful -> when we have to compare elements with each other

# One mistake you almost made      -> not doing task 6 

# One concept that became clearer  -> masking and filtering and metadata


# task 6 — Performance Comparison (MANDATORY)


# ----- Loop-based computation -----
start_time = time.time()
loop_result = []
for x in readings:
    y = x**2 + 2*x + 5
    loop_result.append(y)
loop_time = time.time() - start_time

# ----- Vectorized computation -----
start_time = time.time()
vector_result = readings**2 + 2*readings + 5
vector_time = time.time() - start_time
print(f"Loop time       : {loop_time:.6f} seconds")
print(f"Vectorized time : {vector_time:.6f} seconds")


main_end=time.time()
print(f"Total Execution Time: {main_end-main_Start:.6f} seconds")







# #numpy -> fast , same data type arr , c backed , grid of values , contiguous memo
# import numpy as np

# # Boolean Masking (EXTREMELY IMPORTANT)
# arr= np.array([10, 20, 30, 40, 50])
# mask = arr > 25
# print(mask)  # Output: [False False  True  True  True]
# filtered_arr = arr[mask]
# print(filtered_arr)  # Output: [30 40 50]           #equivalent to arr[arr>25]







# #Comparisons: > < ==
# # arr = np.array([10, 20, 30, 40])
# # print(arr > 25)  # [False False  True  True]
# # print(arr < 25)  # [ True  True False False]
# # print(arr == 20) # [False  True False False]
# # arr[arr > 25]  # gives values greater than 25
# # arr = np.array([10, 20, 30, 40,50,50,60,70,80,90])              #filtering
# # print(arr[arr > 25])    

# # print(np.sum(arr))
# # print(np.mean(arr))
# # print(np.min(arr))
# # print(np.max(arr))
# # print(np.std(arr))
# # print(np.exp(arr))
# # print(np.sqrt(arr))
# # print(np.log(arr))  









# # arr=np.array([1,2,3,4,5,6,7,7,7,8,9],dtype=np.float32)
# # print(arr,type(arr))
# # arr1=np.array([[1,2,3,4,5,6,7,7,7,8,9],[1,2,3,4,5,6,7,7,7,8,8],[1,2,3,4,5,6,7,7,7,8,8],[1,2,3,4,5,6,7,7,7,8,8]])
# # print(arr1,type(arr1))
# # print(type(np.array([1, "a", 3.5])))
# # print(arr1.shape)  #dimensionsS
# # print(arr1.ndim)   #no of dimensions
# # print(np.zeros((3,4)))  #3 rows 4 columns
# # print(np.ones((6,5),dtype=np.int32))   #2 rows 5 columns
# # random_arrint=np.random.randint(1,100,size=(4,4))
# # print(random_arrint)
# # print(np.arange(0,20)) #start , end , step
# # even =np.arange(0,40,2)
# # odd =np.arange(1,40,2)
# # print(even)
# # print(odd)
# # print(np.linspace(0,1,5))  #start , end , no of values    evenly spaced
# # print(np.linspace(0,5,10))
# # arr = np.array([10, 20, 30, 40])
# # print(arr,type(arr))
# # print(arr.dtype)  # Check the data type of the array elements
# # print(arr.size)   # Check the number of elements in the array
# # print(arr.shape)  # Check the shape of the array
# # print(arr[0])
# # print(arr[-1])
# # print(arr[1:3])
# # #2D Indexing
# # arrd = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
# # print(arrd[0, 0])  # Output: 1 
# # print(arrd[1, 2])  # Output: 6
# # print(arrd[:, 1])  # Output: [2 5 8]