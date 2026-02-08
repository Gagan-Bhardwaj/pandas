#In this we update full coloum not a special index


import pandas as pd
data ={

    "name" : ["gagan" ,"rahul" ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,23,32,22,34,43,32],
    "amount" :[2121,21,21,222,22212,21212,12]
    }

df = pd.DataFrame(data)
print(df)

df['age'] = df['age'] + 2
print(df)