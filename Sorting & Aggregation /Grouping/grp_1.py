import pandas as pd 

data ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [12,23,32,33,32],
    "city" :["rewari","kanina","rajgarh","hisar" ,"mgarh"],
    "pf"  :[1200,2122,5553,3232,5000]
    }

df = pd.DataFrame(data) 

#Grouping means collecting rows that have the same value in a column and treating them as one unit.
# grouped = df.groupby("age")["pf"].sum()
# print(grouped)

#Multiple grouping

grouped = df.groupby(["age" ,"name"])["pf"].sum()
print(grouped)
