import pandas as pd
data ={

    "name" : ["gagan" ,None ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,None,32,22,34,None,32],
    "amount" :[2121,21,21,222,22212,21212,12]
    }

df = pd.DataFrame(data)
print(df)

print('Drop values')
df.dropna(axis=0,inplace=True)
print(df)