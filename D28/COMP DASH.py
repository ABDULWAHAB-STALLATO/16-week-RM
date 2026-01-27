import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df=pd.read_csv("data.csv")
print(df.head())
df.info()
df["date"]=pd.to_datetime(df["date"])

fig, ax=plt.subplots(1, 3, figsize=(15, 12))
sns.lineplot(data=df,x="date",y="sales",ax=ax[0])
ax[0].set_title("Sales Over Time")
# ax[0].annotate("Half Way",xy=(2250,2024-1-19),xytext=(2300,3000),
#             arrowprops=dict(facecolor='black',arrowstyle="->"))
sns.barplot(data=df,x="region",y="sales",hue="category" ,ax=ax[1])
ax[1].set_title("Sales by Region and Category")
sns.histplot(data=df,x="sales",bins=10,hue="region",ax=ax[2])
ax[2].set_title("Sales Distribution by Region")
plt.tight_layout()
plt.savefig("sales_analysis.png",dpi=1000)
plt.show()
















# import matplotlib.pyplot as plt
# import numpy as np

# x = np.arange(1, 11)

# fig, axes = plt.subplots(2, 2)

# for ax in axes.flat:
#     ax.plot(x, x)

# plt.tight_layout()
# plt.show()



# # x = np.arange(1, 11)
# # fig, axes = plt.subplots(2, 1, sharex=True, figsize=(8, 6))
# # axes[0].plot(x, x*2)
# # axes[0].set_title("Sales")
# # axes[1].plot(x, x*3)
# # axes[1].set_title("Profit")
# # plt.show()








# # import matplotlib.pyplot as plt
# # import numpy as np



# # fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# # axes[0].plot(x, x**2)
# # axes[0].set_title("Square")

# # axes[1].plot(x, x**3)
# # axes[1].set_title("Cube")

# # plt.show()
