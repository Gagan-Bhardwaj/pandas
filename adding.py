import pandas as pd
data ={

    "name" : ["gagan" ,"rahul" ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,23,32,22,34,43,32],
    "amount" :[2121,21,21,222,22212,21212,12]
    }

df = pd.DataFrame(data)
print(df)

df["bonus"] = df['amount'] * 0.1   #adding new coloum
print(df)

#using insert method to add coloum on fix location
print("It is done by using insert method")
df.insert(0,"Empolyes_id",[10,20,30,40,50,60,70])
print(df)