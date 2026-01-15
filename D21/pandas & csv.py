import pandas as pd

df=pd.read_csv("student.csv")
print(df.head(5))
df.info()



# 3️⃣ How many rows and columns are there?         5 rows and 10 column
# 4️⃣ What does df.info() reveal?                  it reveals that there are 5 rown 10 cols and datatype of each column(series) and in each columnm num of non null entries and size of data frame
# 5️⃣ List all column names                        student_id    name   age gender  math_score  english_score  science_score  attendance_pct passed   join_date
# 6️⃣ Which columns are numeric?                   student_id  age  math_score  english_score   science_score   attendance_pct 
# 7️⃣ Which columns are categorical (object)?      remaining
# 8️⃣ Is passed really boolean? Why or why not?    nope its string thats why its as object
# 9️⃣ What is the dtype of join_date?              object
# print(df["age"].describe())
print(df.describe())

# Which columns appear in describe() and which do NOT?         numeric appear cause we have to apply statistics thats why
# 12️⃣ Why is attendance_pct included but passed excluded?      cause passed is not numeric
# 13️⃣ Which subject has the highest average score?             science       77.600000


# 14️⃣ Which columns contain missing values?                     age and english_score
# 15️⃣ How many missing values are in each column?               1 and 1 in two of the cols
# 16️⃣ What problems could missing age cause later?              when we have to seprate by age we may face problem
# 17️⃣ What happens if you calculate mean score with missing values?          overall avg will be divided by 1 more 

# 19️⃣ Which columns would you clean first and why?  passed-> cause it would be better to have it in boolean
# 20️⃣ Which column is most dangerous if misinterpreted?     student_id cause its the roll num not marks

# Why is storing "Yes"/"No" worse than True/False?         we can make decision easy using boolean values
# 22️⃣ Why might join_date NOT be auto-detected as datetime?     idk(maybe it dtored as strings but what can we do if we want datetime obj})
# 23️⃣ What would break if math_score was accidentally read as object?     then we can not have it as numeric and perform further operations









# import pandas as pd

# # s = pd.Series([85, 90, 78, 92])
# # print(s)
# # s = pd.Series([85, 90, 78], index=["Ali", "Sara", "Ahmed"])
# # print(s)
# data = {
#     "Name": ["Ali", "Sara", "Ahmed"],
#     "Score": [85, 90, 78],
#     "Passed": [True, True, True],
#     "test": [3,1,3]
# }
# df = pd.DataFrame(data)
# print(df)
# # print("##################")
# # print(df.head(0))
# # print("##################")
# # df.info()
# # print("##################")
# # print(df.describe())
# df["Score"]+=2
# print(df["Score"] > 80)
# print(df[df["Score"] > 80])
