import pandas as pd
df=pd.read_csv("data.csv")
print("-"*120)
print("RAW DATA:")
print(df)
print("-"*120)
df=df.replace("?",pd.NA)
df=df.dropna(subset="name")
df["age"]=df["age"].fillna(method="ffill")
df["score"].fillna(df["score"].dropna().astype(int).mean(),inplace=True)
df["score"]=df["score"].astype(float)
df.loc[df["age"]=="twenty","age"]=20
df["age"]=df["age"].astype(int)
df["gender"]=df["gender"].replace({"M":"MALE","F":"Female"})
df["join_date"]=pd.to_datetime(df["join_date"],errors="coerce")
df["name"]=df["name"].str.strip().str.title()
df["city"]=df["city"].str.strip().str.title()
df.drop_duplicates(subset="name",inplace=True)
# print(df.head(5))
# df.info()
# print(df.isna().sum())
# # print(df)
# print(df["name"].duplicated())
# print(df["email"].duplicated())
# print(df.dtypes)
print("-"*120)
print("CLEAN DATA:")
print(df)
print("-"*120)
df.to_csv("Clean_CSV.csv",index=False)

# print(df.head(5))
# df.info()
# print(df.isna().sum())
# # print(df)
# print(df["name"].duplicated())
# print(df["email"].duplicated())
# print(df.dtypes)
#REPORT:
#Rn we have a messy DF on which lot of work has to be done
#replace ? with NAN
#starting with droping the rows which have no name value
#for age we will use previous student age
#we will keep city as nan and we will fill score (nan) with mean score but before that we have to drop the values(nan) sepreatley and convert it to int
#Now converting score to float type
#to convert age first solely convert twenty to 20
#now convert age to int
#use male and female by replacing m,f in gender
# convert type of join date
#we are going to normalize name and city
# now we are going to look and drop duplicate -> there were no full row duplicate now we are gonna use subset duplicate
# dropping the duplicate by name













































# import pandas as pd
# df=pd.read_csv("data.csv")
# print(df.duplicated().sum())
# print(df.drop_duplicates())
# print(df.duplicated())

# # import pandas as pd

# # df = pd.DataFrame({
# #     "join_date": ["2024-01-15", "15/01/2024", "Jan 15, 2024", "invalid_date"]
# # })
# # # df["join_date"] = pd.to_datetime(df["join_date"])
# # # print(df)

# # # df["join_date"] = pd.to_datetime( df["join_date"],  errors="coerce")
# # # print(df)

# # # df["join_date"] = pd.to_datetime(
# # #     df["join_date"],
# # #     errors="coerce",
# # #     infer_datetime_format=True
# # # )
# # # print(df)

# # # # print(df.isna().sum())
# # # # print(df.isna())
# # # # print(df.dropna())
# # # # print(df.dropna(how="all"))
# # # # print(df.dropna(subset="score"))
# # # # print(df)
# # # # df["score"].fillna(89,inplace=True)
# # # # print(df["score"].fillna(df["score"].mean()))
# # # # print(df.fillna(method="ffill"))
# # # # print(df.fillna(method="bfill"))
# # # # df.replace("?", pd.NA)
# # # # df["gender"]=df["gender"].replace("m","MALE")
# # # # df["gender"]=df["gender"].replace({"m":"MALE","f":"Female"})
# # # # print(df.dtypes)
# # # df["age"] = df["age"].astype(float)
# # # # df["score"] = df["score"].astype(int)->crashes cause NaN alue exist
# # # print(df)