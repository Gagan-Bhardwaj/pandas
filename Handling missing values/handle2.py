#fill the missing values

import pandas as pd
data ={

    "name" : ["gagan" ,"rahul" ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,None,32,22,34,22,32],
    "amount" :[2121,21,21,222,22212,21212,12]
    }

df = pd.DataFrame(data)
# print(df)

# df.fillna(0,inplace=True)
# print(df)


#in this we fill the age using the mean of age
df['age'] = df['age'].fillna(df['age'].mean(), inplace = True)
print(df)