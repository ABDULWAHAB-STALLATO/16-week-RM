import pandas as pd

customers=pd.read_csv("customers.csv")
orders=pd.read_csv("orders.csv")
payments=pd.read_csv("payments.csv")

# customers.info()
# orders.info()
# payments.info()
# print(customers)
# print(orders)
# print(payments)
print(customers.columns)
print(orders.columns)
print(payments.columns)
print("-"*100)
CustomersNorders=pd.merge(customers,orders,how="left",on="customer_id")
print(CustomersNorders)


# What happens to order_id = 5004?     -> there was no customer exist against that

# Why does it behave that way?         -> cause we have prioritise customers

# Would a different join change this?   -> yes we were able to keep that if we use outer
print("-"*100)
add_payments=pd.merge(CustomersNorders,payments,how="left",on="order_id")
print(add_payments)

# Which orders have no payment?         ->5003

# Which customers have multiple orders?      ->101

# Are there rows with no customer name? Why?    -> no there are noo rows because we have give customer id in customer df priority so we did drop the rows where customer dont exist

# Why did you choose each join type?   i used all acc to req where what thing was imp we kept it

# What does each NaN actually mean?    -> naan means that there were no entries at that cloumns by customer

# Is the final table analysis-ready?         -> yes 

print("-"*100)
idex_cust=customers.set_index("customer_id")
idex_ordes=orders.set_index("customer_id")
join_test=idex_cust.join(idex_ordes)
print(join_test)
print("-"*100)
idex_payments=payments.set_index("order_id")
idex_test=join_test.set_index("order_id")
final=idex_test.join(idex_payments)
print(final)
add_payments.to_csv("CLEAN TABLE.csv",index=False)
# import pandas as pd

# # Left DataFrame
# employees = pd.DataFrame({
#     "emp_id": [1, 2, 3],
#     "name": ["Alice", "Bob", "Carol"]
# })

# # Right DataFrame
# salaries = pd.DataFrame({
#     "employee_id": [1, 2, 4],
#     "salary": [50000, 60000, 70000]
# })

# print("Employees:")
# print(employees)

# print("\nSalaries:")
# print(salaries)
# inner_merge = pd.merge(
#     employees,
#     salaries,
#     left_on="emp_id",
#     right_on="employee_id"
# )

# print("\nInner Merge:")
# print(inner_merge)
# left_merge = pd.merge(
#     employees,
#     salaries,
#     how="left",
#     left_on="emp_id",
#     right_on="employee_id"
# )

# print("\nLeft Merge:")
# print(left_merge)
# right_merge = pd.merge(
#     employees,
#     salaries,
#     how="right",
#     left_on="emp_id",
#     right_on="employee_id"
# )

# print("\nRight Merge:")
# print(right_merge)
# outer_merge = pd.merge(
#     employees,
#     salaries,
#     how="outer",
#     left_on="emp_id",
#     right_on="employee_id"
# )

# print("\nOuter Merge:")
# print(outer_merge)
# print(employees.shape)