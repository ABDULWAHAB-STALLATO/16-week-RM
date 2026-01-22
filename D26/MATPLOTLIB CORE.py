# fig, ax = plt.subplots(...)
# ax.set_title(...)
# ax.set_xlabel(...)
# ax.set_ylabel(...)



import matplotlib.pyplot as plt
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
revenue = [42000, 46000, 48000, 47000, 51000, 54000]
target_revenue = 50000

fig, ax = plt.subplots(figsize=(10, 10))
ax.set_title("Monthly Revenue")
ax.set_xlabel("Month")
ax.set_ylabel("Revenues")
ax.plot(months,revenue,label="Actual Revenue",marker='o')
ax.axhline(y=target_revenue,label="TARGET REVENUE",linestyle='--')
ax.legend()
ax.grid(True)
plt.show()
fig.savefig("MONTHL_REVENUE(kpi).png",dpi=1000)



fig, ax = plt.subplots(figsize=(10, 10))
ax.bar(months, revenue, label="Actual Revenue")
ax.set_title("Monthly Revenue (Bar)")
ax.axhline(y=target_revenue,label="TARGET REVENUE",linestyle='--')
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.legend()
fig.savefig("monthly_revenue_bar.png", dpi=1000, bbox_inches="tight")
plt.show()


fig, ax = plt.subplots(figsize=(10, 10))
ax.hist(revenue, bins=6)
ax.set_title("Revenue Distribution(HIST)")
ax.set_xlabel("Revenue")
ax.set_ylabel("Frequency")
# ax.axhline(y=target_revenue,label="TARGET REVENUE",linestyle='--')
fig.savefig("monthly_revenue_hist.png", dpi=1000, bbox_inches="tight")
plt.show()






# import matplotlib.pyplot as plt

# fig, ax = plt.subplots()
# ax.plot([1,2,3], [10,15,13])
# figsize=(10, 4)
# plt.show()

# fig.savefig("plot.png", dpi=200)










# # import matplotlib.pyplot as plt
# # import numpy as np

# # data = np.random.randn(1000)

# # fig, ax = plt.subplots()
# # ax.hist(data, bins=5)
# # plt.show()

# # import matplotlib.pyplot as plt

# # fig, ax = plt.subplots(figsize=(10, 10))
# # # ax.plot([1,2,3,4,5,7,5],[1,4,3,2,4,5,6] ,marker="o",linestyle='--')
# # # ax.set_title("OUR PLOT")
# # # ax.set_xlabel("YOMOLOPO")
# # # ax.set_ylabel("Chankana")
# # # ax.set_xticks([1, 2, 3, 4])
# # # ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
# # regions = ["North", "South", "East"]
# # sales = [120, 90, 150]

# # ax.bar(regions, sales)

# # plt.show()
# # # import matplotlib.pyplot as plt

# # # x = [1, 2, 3, 4]
# # # y = [10, 15, 13, 17]
# # # z = [12, 12, 12, 12]

# # # fig, ax = plt.subplots()
# # # ax.plot(x, y, label="Sales")
# # # ax.plot(x, z, label="Target")
# # # ax.legend()
# # # ax.set_xticks([1, 2, 3])
# # # ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4"])

# # # plt.show()
