import pandas as pd
data ={

    "name" : ["gagan" ,None ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,None,32,22,34,43,32],
    "amount" :[2121,21,21,222,22212,21212,12]
    }

df = pd.DataFrame(data)
print(df)

#Find the missing values
df.isnull()
print(df)

#COUNT HOW MANY VALUES IS MISSING
print(df.isnull().sum())
