import pandas as pd

df1 = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["Delhi", "Mumbai", "Jaipur"]
})

df2 = pd.DataFrame({
    "id": [1, 2, 3],
    "city": ["New Delhi", "Bombay", "Jaipur"]
})


merge = pd.merge(df1,df2 , on="id" , suffixes=("_x" ,"_y"))
merge = merge.drop(columns=["city_y"])
merge = merge.rename(columns={"city_x" : "city"})
print(merge)

# #   id  city_x     city_y. #this is output and we solve _x and _y problem
# 0   1   Delhi  New Delhi
# 1   2  Mumbai     Bombay
# 2   3  Jaipur     Jaipur