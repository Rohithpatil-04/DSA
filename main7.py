#calculate revenue for each order
df["price_category"]=df["price"].apply(
lambda x:"premium" if x>100
     else "medium" if x>=30
     else "budget"
)
print(df)