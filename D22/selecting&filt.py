import pandas as pd 

df=pd.read_csv("students_day22.csv")
# print(df)
print(df.head(5))
print("-"*40)
df.info()
print("-"*40)
print(df.columns)
print("-"*40)
print(df["score"])
print(type(df["score"]))
print("-"*40)
print(df[["name","score"]])
print(type(df[["name","score"]]))
print("-"*40)
filter=df[(df["score"]>85)&(df["city"]=="Karachi")]
print(filter)
print(type(filter))
print("-"*40)
print(df.loc[df["passed"],["name","score","city"]])
print("-"*40)
print(df.nlargest(3,"score")[["name","score","city"]])
print("-"*40)
# df[df["score"]>90]["city"]="Topper"
df.loc[df["score"]>90,["city"]]="Topper"
print(df)
print("-"*40)
# high_score=df[df["score"]>=85]
# high_score["category"]="High"
# print(df)
# print(high_score)
high_score=df[df["score"]>=85].copy()
high_score["category"]="High"
print(df)
print(high_score)
print("-"*40)
df["NEW COL"]="HAPPY TO USE PY"
print(df)
print("-"*40)
print(df.iloc[0:3,1:4])
df.to_csv("students_updated.csv", index=False)

# import pandas as pd

# data = {
#     "name": ["Ali", "Sara", "Ahmed", "Zara", "Usman"],
#     "age": [21, 22, 20, 23, 21],
#     "score": [88, 92, 79, 95, 85],
#     "city": ["Lahore", "Karachi", "Lahore", "Islamabad", "Karachi"]
# }

# df = pd.DataFrame(data)
# # print(df.loc[0,"name"])
# # df["Age"].plot(kind="hist")    # Histogram
# # df.plot(x="Name", y="Salary", kind="bar")
# # print(df.loc[df["age"]>21,["name"]])
# # df[df["score"] > 85]["city"].copy() = "Topper"
# print(df.nlargest(2,"score"))