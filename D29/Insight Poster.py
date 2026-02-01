import matplotlib.pyplot as plt
import numpy as np

# Sample data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
sales = [45, 52, 58, 55, 62, 70, 75, 80, 85, 95, 100, 105]

fig, ax = plt.subplots(figsize=(12, 7))

# Main plot
ax.plot(range(1, 13), sales, linewidth=3, color="#02F8E0", marker='o', markersize=8)                       

# Highlight a region (Holiday season)
ax.axvspan(10, 12, alpha=0.15, color='gold')

# Annotate peak
ax.annotate('Holiday spike', 
            xy=(12, 105), xytext=(10.5, 110),
            arrowprops=dict(arrowstyle='->', lw=2, color='black'),
            fontsize=13, fontweight='bold')

# Reference line (target)
ax.axhline(80, color='red', linestyle='--', linewidth=1.5, alpha=0.7)
ax.text(1, 82, 'Target: $80K', fontsize=11, color='red')

# Styling
ax.set_title("Sales Hit Target in August, Then Surged 30% in Q4", 
             fontsize=16, fontweight='bold', loc='left', pad=20)
ax.set_xlabel("Month", fontsize=12)
ax.set_ylabel("Sales ($K)", fontsize=12)
ax.set_xticks(range(1, 13))
ax.set_xticklabels(months)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.grid(axis='y', alpha=0.3, linestyle=':')

plt.tight_layout()
plt.savefig("FIG.png",dpi=1000)
plt.show()




# import matplotlib.pyplot as plt
# import numpy as np
# fig, ax = plt.subplots(figsize=(9, 5))

# x = np.arange(1, 13)
# revenue = [50, 55, 60, 58, 62, 70, 85, 90, 88, 95, 100, 105]

# ax.plot(x, revenue, linewidth=2.5, color='#F18F01')

# # Shade Q4 (Oct-Dec)
# ax.axvspan(10, 12, alpha=0.2, color='green', label='Q4 Holiday Boost')

# ax.set_title("Revenue with Q4 Highlighted")
# ax.set_xlabel("Month")
# ax.set_ylabel("Revenue ($K)")
# ax.legend()
# ax.spines['top'].set_visible(False)
# ax.spines['right'].set_visible(False)
# plt.show()



# # fig, ax = plt.subplots(figsize=(10, 6))

# # months = np.arange(1, 13)
# # product_a = np.random.randint(50, 100, 12)
# # product_b = np.random.randint(40, 90, 12)
# # product_c = np.random.randint(60, 110, 12)

# # # Plot all in gray first
# # ax.plot(months, product_a, color='lightgray', linewidth=1.5, label='Product A')
# # ax.plot(months, product_b, color='lightgray', linewidth=1.5, label='Product B')

# # # Highlight Product C
# # ax.plot(months, product_c, color='#E63946', linewidth=3, label='Product C (Our Focus)')

# # ax.set_title("Product C Outperformed Others in H2", fontsize=14, loc='left')
# # ax.set_xlabel("Month")
# # ax.set_ylabel("Sales")
# # ax.legend()
# # ax.spines['top'].set_visible(False)
# # ax.spines['right'].set_visible(False)
# # plt.show()
# # # Cluttered example
# # x = [1, 2, 3, 4, 5]
# # y = [10, 25, 20, 35, 30]

# # plt.figure(figsize=(8, 5))
# # plt.plot(x, y, marker='o', linestyle='--', linewidth=2, markersize=10)
# # plt.grid(True, which='both', linestyle=':', linewidth=0.5)
# # plt.title("Monthly Sales Performance Q1 2024", fontsize=14, fontweight='bold')
# # plt.xlabel("Month Number", fontsize=12)
# # plt.ylabel("Sales (in thousands)", fontsize=12)
# # plt.xticks([1, 2, 3, 4, 5], ['Jan', 'Feb', 'Mar', 'Apr', 'May'])
# # plt.legend(['Sales'], loc='upper left', frameon=True)
# # plt.show()

# # fig, ax = plt.subplots(figsize=(8, 5))

# # # Clean version
# # ax.plot(x, y, linewidth=2.5, color='#2E86AB')
# # ax.spines['top'].set_visible(False)
# # ax.spines['right'].set_visible(False)
# # ax.set_title("Sales grew 3x from Jan to Apr", 
# #              fontsize=14, loc='left', pad=20)
# # ax.set_ylabel("Sales ($000s)")
# # ax.set_xticks([1, 2, 3, 4, 5])
# # ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May'])

# # plt.tight_layout()
# # plt.show()

# # fig, ax = plt.subplots(figsize=(9, 5))

# # x = [1, 2, 3, 4, 5, 6]
# # y = [10, 12, 15, 25, 30, 28]

# # ax.plot(x, y, linewidth=2.5, color='#A23B72', marker='o', markersize=8)

# # # Annotate the peak
# # ax.annotate('Peak sales here!', 
# #             xy=(5, 30),  # Point to annotate
# #             xytext=(4, 35),  # Where text appears
# #             arrowprops=dict(arrowstyle='->', color='blue', lw=1.5),
# #             fontsize=12,
# #             bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

# # ax.set_title("Annotation Example: Highlighting Key Points")
# # ax.spines['top'].set_visible(False)
# # ax.spines['right'].set_visible(False)
# # plt.show()



# # # Colorblind-friendly example
# # import seaborn as sns
# # import matplotlib.pyplot as plt
# # import numpy as np
# # sns.set_palette("colorblind")  # Built-in safe palette


# # # Convert to grayscale test
# # plt.gray()
# # plt.bar(['A', 'B', 'C'], [10, 20, 15])
# # plt.show()







# # # Categorical example
# # # categories = ['A', 'B', 'C', 'D', 'E']
# # # values = [23, 45, 56, 78, 32]
# # # colors_categorical = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

# # # plt.bar(categories, values, color=colors_categorical)
# # # plt.title("Categorical Colors: Each Group Distinct")
# # # plt.show()

# # # # Diverging example
# # # data = np.random.randn(10)  # Positive and negative
# # # colors_diverging = ['red' if x < 0 else 'blue' for x in data]

# # # plt.bar(range(10), data, color=colors_diverging)
# # # plt.axhline(0, color='black', linewidth=0.8)
# # # plt.title("Diverging Colors: Red = Loss, Blue = Gain")
# # # plt.show()