import pandas as pd 

data ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [12,23,32,33,32],
    "city" :["rewari","kanina","rajgarh","hisar" ,"mgarh"],
    "pf"  :[1200,2122,5553,3232,5000]
    }

df = pd.DataFrame(data)   #df = pd.DataFrame(data , index=[1,2,0,5,4]) we use this also

print(df)

#Multiple coloum shorting is not done by using list , change by method in list
print(df.sort_values(by=["age" , "pf"],ascending=[True ,False] , inplace=True))  #in ascending we target multiple coloum using list
print(df.reset_index(drop=True,inplace=True))
print(df)

print(df.sort_index(ascending=True))
print(df)