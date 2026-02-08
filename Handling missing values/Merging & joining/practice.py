import pandas as pd


df1 = {
    "id" : [1,1,2],
    "product" : ["pen","pencil","eraser"]
}

df2 = {
    "id" : [1,2],
    "price" : [10,5]
}

d1 = pd.DataFrame(df1)
d2 = pd.DataFrame(df2)

# d1_unique = d1.drop_duplicates(subset="id")
d1_unique = d1.drop("id")
print(d1_unique)
merge = pd.merge(d1_unique,d2 , on="id" , how="inner")
print(merge)