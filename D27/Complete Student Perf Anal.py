import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

df=pd.read_csv("students_performance_large.csv")
print(df.head(10))
print(f"\nDataset shape: {df.shape}")
df["study_hours"]=df["study_hours"].fillna(df["study_hours"].mean())
df["math_score"]=df["math_score"].fillna(df["math_score"].mean()).astype(int)
df["reading_score"]=df["reading_score"].fillna(df["reading_score"].mean()).astype(int)
df["attendance_percent"]=df["attendance_percent"].fillna(df["attendance_percent"].mean())
df.dropna(inplace=True)
df.info()

plt.figure(figsize=(10, 8))
plt.subplot()
sns.barplot(data=df, x='class', y='math_score', ci=99)        # -> class c but mostly all are approx equal
plt.title("Math Score by Class (99% CI)")
plt.tight_layout()
plt.ylim(0, 100)
plt.savefig("math_score_by_class_99ci.png",dpi=1000)
plt.show()


plt.figure(figsize=(10, 8))
plt.subplot()
sns.boxplot(data=df, x='class', y='math_score')
plt.title("Math Score by Class (Boxplot)")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("math_score_by_class_boxplot.png",dpi=1000)
plt.show()


plt.figure(figsize=(10, 8))
plt.subplot()
sns.barplot(data=df, x='class', y='math_score', hue='gender')          #->almost same
plt.title("Math Score by Class and Gender (Barplot)")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("math_score_by_class_gender_barplot.png",dpi=1000)
plt.show()



plt.figure(figsize=(10, 8))
plt.subplot(1,2,1)
sns.scatterplot(data=df, x='attendance_percent', y='math_score') 
plt.title("Math Score vs Attendance (Scatterplot)")        
plt.tight_layout()

plt.subplot(1,2,2)
sns.scatterplot(data=df,x="attendance_percent",y="reading_score")
plt.title("Reading Score vs Attendance (Scatterplot)")
plt.savefig("math_score_vs_attendance_scatterplot.png",dpi=1000)
plt.show()


plt.figure(figsize=(14, 6))
plt.subplot(1, 2, 1)
sns.boxplot(data=df, x='class', y='math_score', hue='gender')
plt.title('Math Score by Class and Gender (Boxplot)')
plt.ylim(0, 100)

plt.subplot(1, 2, 2)
sns.violinplot(data=df, x='class', y='reading_score', hue='gender', split=True)
plt.title('Reading Score by Class and Gender (Violin)')
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("math_score_by_class_gender_boxplot.png",dpi=1000)          #to principal caue it have plot sscores with respect to class and gender
plt.show()













# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd
# import numpy as np

# # Set style for better-looking plots
# sns.set_style("whitegrid")

# # Create sample data
# # np.random.seed(42)
# df = pd.DataFrame({
#     'hours_studied': np.random.randint(1, 10, 100),
#     'score': np.random.randint(40, 100, 100),
#     'class': np.random.choice(['A', 'B', 'C'], 100),
#     'gender': np.random.choice(['Male', 'Female'], 100)
# })

# # Add correlation between hours and score
# df['score'] = df['hours_studied'] * 8 + np.random.randint(-10, 10, 100)
# df['score'] = df['score'].clip(0, 100)

# # print(df.head(40))
# # print(f"\nDataset shape: {df.shape}")
# # Basic scatterplot
# plt.figure(figsize=(10, 8))

# plt.subplot(2, 2, 1)
# sns.scatterplot(data=df, x='hours_studied', y='score')
# plt.title('Hours vs Score (Basic)')

# # With categories (hue)
# plt.subplot(2, 2, 2)
# sns.scatterplot(data=df, x='hours_studied', y='score', hue='class')
# plt.title('Hours vs Score by Class')

# # plt.tight_layout()
# plt.show()

# # What to read:
# # - Upward trend = positive correlation
# # - Different colors cluster differently = group behavior
# # - Spread = variance in data

# # Barplot automatically groups and computes mean
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 3, 1)
# sns.barplot(data=df, x='class', y='score')
# plt.title('Average Score by Class\n(with 95% CI)')

# plt.subplot(1, 3, 2)
# sns.barplot(data=df, x='class', y='score', errorbar=None)
# plt.title('Average Score by Class\n(no error bars)')

# plt.subplot(1, 3, 3)
# sns.barplot(data=df, x='class', y='score', hue='gender')
# plt.title('Average Score by Class & Gender')

# plt.tight_layout()
# plt.show()

# # What error bars mean:
# # Small bar = stable/confident estimate
# # Large bar = noisy data or small sample
# # Compare different CI levels
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 3, 1)
# sns.barplot(data=df, x='class', y='score', ci=68)
# plt.title('68% Confidence Interval')
# plt.ylim(0, 100)

# plt.subplot(1, 3, 2)
# sns.barplot(data=df, x='class', y='score', ci=95)
# plt.title('95% Confidence Interval (default)')
# plt.ylim(0, 100)

# plt.subplot(1, 3, 3)
# sns.barplot(data=df, x='class', y='score', ci=99)
# plt.title('99% Confidence Interval')
# plt.ylim(0, 100)

# plt.tight_layout()
# plt.show()

# print("Higher CI% = wider bars = more conservative estimate")
# # Histplot for distribution
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 3, 1)
# sns.histplot(data=df, x='score', bins=15)
# plt.title('Score Distribution')

# plt.subplot(1, 3, 2)
# sns.histplot(data=df, x='score', hue='class', bins=15)
# plt.title('Score Distribution by Class\n(overlay)')

# plt.subplot(1, 3, 3)
# sns.histplot(data=df, x='score', hue='class', multiple='stack', bins=15)
# plt.title('Score Distribution by Class\n(stacked)')

# plt.tight_layout()
# plt.show()

# # What to read:
# # - Symmetric vs skewed
# # - Multiple peaks (bimodal)
# # - Long tails
# # Boxplot for distribution summary
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 3, 1)
# sns.boxplot(data=df, x='class', y='score')
# plt.title('Score Distribution by Class')

# plt.subplot(1, 3, 2)
# sns.boxplot(data=df, y='score')
# plt.title('Overall Score Distribution')

# plt.subplot(1, 3, 3)
# sns.boxplot(data=df, x='class', y='score', hue='gender')
# plt.title('Score by Class & Gender')

# plt.tight_layout()
# plt.show()

# # Boxplot components:
# # - Box = IQR (25th to 75th percentile)
# # - Line in box = median
# # - Whiskers = 1.5 × IQR
# # - Dots = outliers
# # Violinplot = boxplot + distribution shape
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 3, 1)
# sns.violinplot(data=df, x='class', y='score')
# plt.title('Violin: Distribution Shape by Class')

# plt.subplot(1, 3, 2)
# sns.boxplot(data=df, x='class', y='score')
# plt.title('Boxplot: Same Data')

# plt.subplot(1, 3, 3)
# # Side-by-side comparison
# sns.violinplot(data=df, x='class', y='score', hue='gender', split=True)
# plt.title('Violin by Class & Gender (split)')

# plt.tight_layout()
# plt.show()

# # When to use:
# # Violin > Boxplot when you care about distribution shape
# # Boxplot > Violin when you care about outliers

# # CRITICAL: Understand the difference
# plt.figure(figsize=(12, 4))

# plt.subplot(1, 2, 1)
# sns.countplot(data=df, x='class')
# plt.title('Countplot: How many in each class?\n(counts occurrences)')
# plt.ylabel('Count')

# plt.subplot(1, 2, 2)
# sns.barplot(data=df, x='class', y='score')
# plt.title('Barplot: Average score per class\n(aggregates numeric values)')
# plt.ylabel('Average Score')

# plt.tight_layout()
# plt.show()

# print("❌ Don't use countplot when you want averages!")
# print("✅ Use barplot for mean/sum/median of numeric values")

# # Compare Pandas vs Seaborn
# plt.figure(figsize=(12, 4))

# # Pandas way (manual grouping needed)
# plt.subplot(1, 2, 1)
# df.groupby('class')['score'].mean().plot(kind='bar')
# plt.title('Pandas .plot()\n(manual grouping, no CI)')
# plt.ylabel('Average Score')

# # Seaborn way (automatic)
# plt.subplot(1, 2, 2)
# sns.barplot(data=df, x='class', y='score')
# plt.title('Seaborn barplot\n(auto-grouping, with CI)')
# plt.ylabel('Average Score')

# plt.tight_layout()
# plt.show()

# print("\n📊 When to use what:")
# print("Pandas .plot() → quick checks, simple plots")
# print("Seaborn → analysis, presentations, statistical plots")
# print("Matplotlib → full control, custom production charts")