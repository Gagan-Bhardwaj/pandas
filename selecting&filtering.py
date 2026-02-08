import pandas as pd
data ={

    "name" : ["gagan" ,"rahul" ,"mohan","raj","kalu","sahil","sachin"],
    "age" : [12,23,32,22,34,43,32],
    "overtime" :[2121,21334,21333,22244,22212,21212,12444]
    }
df = pd.DataFrame(data)
print(df)

print("It is a single coloum")
name = df["name"]
print(name)

#for multiple coloum

coloum = df[["name" , "age"]]
print(coloum)



#Filtering rows
print("/n It is multiple coloum")
print(df[(df["age"] > 30) & (df["overtime"] > 500)]) #in this we using and 
print(df[(df["age"] > 30) | (df["overtime"] > 500)])    #in this we using or