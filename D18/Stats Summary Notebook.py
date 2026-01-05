import statistics as stats
# import numpy as np
balanced_data = [
    68, 70, 69, 71, 70, 69, 72, 68, 70, 71,
    69, 70, 68, 72, 71, 69, 70, 68, 71, 70
]

skewed_data = [
    15, 18, 20, 22, 25, 28, 30, 35,
    40, 45, 50, 60, 80, 120, 200
]

outlier_data = [
    10, 12, 11, 13, 12, 11, 14, 13,
    12, 11, 1000, -300
]
balanced_data.sort()
print(f"Balanced Data:{balanced_data} \nlength:{len(balanced_data)}")
print(f"Mean: {stats.mean(balanced_data)}")
print(f"MEAN MANUAL: {sum(balanced_data)/len(balanced_data)}")
print(f"Median: {stats.median(balanced_data)}")
if len(balanced_data)%2==0 :
    print("Median Manual:",(balanced_data[len(balanced_data)//2]+balanced_data[(len(balanced_data)//2)-1])/2)
else:
     print("Median Manual:", balanced_data[len(balanced_data)//2])
print(f"Mode: {stats.multimode(balanced_data)}")               #Returns a list of all values that tie for most frequent.
print("MODE MANUAL:",max(balanced_data,key=balanced_data.count))
print(f"Variance: {stats.variance(balanced_data)}")
print(f"Standard Deviation: {stats.stdev(balanced_data)}")
skewed_data.sort()
print(f"\nSkewed Data:{skewed_data} \nlength:{len(skewed_data)}")
print(f"Mean: {stats.mean(skewed_data)}")
print(f"Median: {stats.median(skewed_data)}")
print(f"Mode: {stats.mode(skewed_data)}")
print(f"Variance: {stats.variance(skewed_data)}")
print(f"Standard Deviation: {stats.stdev(skewed_data)}")
outlier_data.sort()
print(f"\nOutlier Data:{outlier_data} \nlength:{len(outlier_data)}")
print(f"Mean: {stats.mean(outlier_data)}")
print(f"Median: {stats.median(outlier_data)}")
print(f"Mode: {stats.mode(outlier_data)}")
print(f"Variance: {stats.variance(outlier_data)}")
print(f"Standard Deviation: {stats.stdev(outlier_data)}")



# import statistics as stats
# import numpy as np

# data = np.random.randint(1, 100, size=1000)  # Generating random data
# print("Data Summary Statistics:")
# print(np.mean(data))
# print(np.median(data))
# print(stats.mean(data))
# print(stats.median(data))
# print(stats.mode(data))
# # print(stats.variance(data))
# # print(stats.stdev(data))
# print(np.min(data))
# print(np.max(data))