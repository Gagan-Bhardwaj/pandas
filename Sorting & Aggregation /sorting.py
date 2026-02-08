import pandas as pd 

data ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [12,23,32,33,32],
    "city" :["rewari","kanina","rajgarh","hisar" ,"mgarh"]
    }

df = pd.DataFrame(data)
print(df)

print(df.sort_values(by="name" , ascending=True , inplace=True))
print(df.reset_index(drop = True ,inplace = True )) #drop is used to drop old index ,reset index gives a new index
print(df)