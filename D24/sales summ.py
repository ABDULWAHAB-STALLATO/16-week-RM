import pandas as pd

df=pd.read_csv("sales_data_day24.csv")
print(df)
# df.info()
print(df.isna().sum())
print(df.duplicated())
#there were no missing value we just need to covert date to its type rest of data is good even no duplicate
df["date"]=pd.to_datetime(df["date"],errors="coerce")
# df.info()
total_sales_byRegion=df.groupby("region")["sales"].sum()
total_quantity_byRegion=df.groupby("region")["quantity"].sum()
num_of_orders_perRegion=df.groupby("region")["order_id"].count()
sort_region_by_totalsale=total_sales_byRegion.sort_values(ascending=False)
print(total_sales_byRegion)
print(total_quantity_byRegion)
print(num_of_orders_perRegion)
print(sort_region_by_totalsale)
total_sales_by_regionANDcategory=df.groupby(["region","category"])["sales"].sum()#, as_index = False
print(total_sales_by_regionANDcategory)
order_per_category=df.groupby("category")["order_id"].count()
avg_sale_per_order_by_category= (df.groupby("category")["sales"].sum()/order_per_category)
print(avg_sale_per_order_by_category)
each_region_stats=df.groupby("region")["sales"].agg(total="sum",avg="mean",count="count")
print(each_region_stats)
order_exist_for_each_category_by_valuecount=df["category"].value_counts(normalize=True)*100
order_exist_for_each_category_by_size=df.groupby("category")["order_id"].size()
print(order_exist_for_each_category_by_valuecount)
print(order_exist_for_each_category_by_size)
table=pd.pivot_table( df,index="region",columns="category",values="sales",aggfunc=sum,margins=True)
print(table)
table2=pd.pivot_table(df, index="region",columns="sub_category",values="quantity",aggfunc="sum")
print(table2)
each_region_perc_contr=(total_sales_byRegion/df["sales"].sum())*100
print(each_region_perc_contr)
each_category_perc_contr=(df.groupby("category")["sales"].sum()/df["sales"].sum())*100
print(each_category_perc_contr)
category_sale_in_region=(total_sales_by_regionANDcategory/total_sales_byRegion)*100
print(category_sale_in_region)
category_stats = df.groupby("category")["sales"].agg(
    total_sales="sum",
    min_sales="min",
    max_sales="max",
    sales_range=lambda x: x.max() - x.min()
)
print(category_stats)

# import pandas as pd

# df = pd.DataFrame({
#     "region": ["East", "West", "East", "South", "West"],
#     "category": ["A", "A", "B", "B", "A"],
#     "sales": [100, 200, 150, 120, 300]
# })
# # print(type(df.groupby("region")["sales"].sum()))
# # print(df.groupby("region")["sales"].sum())
# # print(df.groupby("region")["sales"].agg(["sum", "mean", "count"]))
# # print(df.groupby(["region", "category"])["sales"].sum())          
# # print(df.groupby(["region","category"])["sales"].agg(["sum","count","mean"]))         
# # print(df.groupby(["region", "category"], as_index=False)["sales"].agg(["sum","count","mean"]))   
# # df1=df.groupby(["region", "category"], as_index=False).agg(
# #     total_sales=("sales", "sum"),
# #     avg_sales=("sales", "mean"),
# #     orders=("sales", "count")
# # )
# # print(df1)        
# # print(df.groupby("region")["sales"].agg(our_func=(lambda x: x.max() - x.min()))) 
# # print(df[["region"]].value_counts())
# # print(df.groupby("region").size())
# # print(df["region"].value_counts(normalize=True)*100 )
# # print(pd.pivot_table(
# #     df,
# #     index="region",
# #     columns="category",
# #     values="sales",
# #     aggfunc="sum"
# # )
# # )
# # print(pd.pivot_table(
# #     df,
# #     index="category",
# #     columns="region",
# #     values="sales",
# #     aggfunc="sum"
# # )
# # # )
# # print(pd.pivot_table(
# #     df,
# #     index="region",
# #     columns="category",
# #     values="sales",
# #     aggfunc="sum",
# #     margins=True
# # )
# #                         )      
# regAndCateg=df.groupby(["region","category"],as_index=False)["sales"].agg("sum")
# total_sales=regAndCateg["sales"].sum()
# regAndCateg["Contribution"]= (regAndCateg["sales"]/total_sales*100)
# print(regAndCateg)
