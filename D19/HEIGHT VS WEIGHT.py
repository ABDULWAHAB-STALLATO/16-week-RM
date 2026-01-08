import numpy as np
import matplotlib.pyplot as plt

height = np.array([150, 155, 160, 162, 165, 167, 170, 172, 175, 177, 180, 182, 185, 188, 190,165])
weight = np.array([50, 52, 55, 56, 58, 60, 62, 64, 66, 68, 70, 72, 75, 77, 80,100])

plt.figure(figsize=(10,10))
plt.scatter(height, weight)
plt.title("Height vs Weight")
plt.xlabel("Height in (cm)")
plt.ylabel("Weight in (kg)")
plt.grid(True)
plt.show()

print(np.cov(height, weight))  # Covariance matrix
print(np.corrcoef(height, weight))  # Correlation matrix

# we can see that height and weight have a positive correlation(0.9) its strong positive, meaning as height increases, weight tends to increase as well.
# when we have outliers(point 16 then correlation decreases to 0.59 moderate positive correlation(means get weaker))










# import numpy as np
# import matplotlib.pyplot as plt

# # -----------------------------
# # 1️⃣ Original Dataset (Positive correlation)
# # -----------------------------
# height = np.array([150, 155, 160, 162, 165, 167, 170, 172, 175, 177, 180, 182, 185, 188, 190,165])
# weight = np.array([50, 52, 55, 56, 58, 60, 62, 64, 66, 68, 70, 72, 75, 77, 80,100])

# # -----------------------------
# # 2️⃣ Negative Linear Dataset
# # -----------------------------
# np.random.seed(0)
# weight_neg = 110 - weight + np.random.randint(-1,2,size=len(weight))  # small noise

# # -----------------------------
# # 3️⃣ Non-linear Dataset
# # -----------------------------
# weight_nonlin = 0.05*(height - 170)**2 + 55  # quadratic curve

# # -----------------------------
# # 4️⃣ Mixed / Scattered Dataset
# # -----------------------------
# np.random.seed(42)
# weight_mixed = weight + np.random.randint(-5,6,size=len(weight))  # add random noise
# weight_mixed[-1] = 40  # extreme outlier

# # -----------------------------
# # 5️⃣ Scatter Plots
# # -----------------------------
# plt.figure(figsize=(16,4))

# plt.subplot(1,4,1)
# plt.scatter(height, weight, c='blue')
# plt.title("Original: Positive")
# plt.xlabel("Height")
# plt.ylabel("Weight")
# plt.grid(True)

# plt.subplot(1,4,2)
# plt.scatter(height, weight_neg, c='red')
# plt.title("Negative Linear")
# plt.xlabel("Height")
# plt.grid(True)

# plt.subplot(1,4,3)
# plt.scatter(height, weight_nonlin, c='green')
# plt.title("Non-linear")
# plt.xlabel("Height")
# plt.grid(True)

# plt.subplot(1,4,4)
# plt.scatter(height, weight_mixed, c='purple')
# plt.title("Mixed / Scattered")
# plt.xlabel("Height")
# plt.grid(True)

# plt.tight_layout()
# plt.show()

# # -----------------------------
# # 6️⃣ Covariance and Correlation Matrices
# # -----------------------------
# datasets = {
#     "Original": weight,
#     "Negative Linear": weight_neg,
#     "Non-linear": weight_nonlin,
#     "Mixed/Scattered": weight_mixed
# }

# for name, w in datasets.items():
#     cov = np.cov(height, w)
#     corr = np.corrcoef(height, w)
#     print(f"--- {name} ---")
#     print("Covariance Matrix:\n", cov)
#     print("Correlation Matrix:\n", corr)
#     print(f"Correlation coefficient: {corr[0,1]:.2f}\n")






# import matplotlib.pyplot as plt

# x = [1, 2, 3, 4]
# y = [2, 4, 6, 8]

# plt.figure(figsize=(12,4))

# # Scatter
# plt.subplot(1,3,1)
# plt.scatter(x, y, c='red')
# plt.title("Scatter Plot")

# # Line
# plt.subplot(1,3,2)
# plt.plot(x, y, c='green', marker='o')
# plt.title("Line Plot")

# # Bar
# plt.subplot(1,3,3)
# plt.bar(x, y, color='blue')
# plt.title("Bar Plot")

# plt.show()
# x = [1, 2, 3, 4]
# y = [2, 4, 6, 8]

# plt.figure(figsize=(12,4))

# # Scatter
# plt.subplot(1,3,1)
# plt.scatter(x, y, c='red')
# plt.title("Scatter Plot")

# # Line
# plt.subplot(1,3,2)
# plt.plot(x, y, c='green', marker='o')
# plt.title("Line Plot")

# # Bar
# plt.subplot(1,3,3)
# plt.bar(x, y, color='blue')
# plt.title("Bar Plot")

# plt.show()
