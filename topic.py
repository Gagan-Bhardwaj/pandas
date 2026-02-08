import pandas as pd
data ={

    "name" : ["gagan" ,"rahul" ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,23,32,22,34,43,32],
    "Sallary" :[2121,21,21,222,22212,21212,12]
    }
df = pd.DataFrame(data)
print(df)

print(f'shape:{df.shape}')  #by using this we find shape and size
print(f'shape:{df.columns}')