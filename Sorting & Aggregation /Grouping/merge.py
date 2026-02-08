import pandas as pd 

data1 ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [12,23,32,33,32],
    "city" :["rewari","kanina","rajgarh","hisar" ,"mgarh"],
    "pf"  :[1200,2122,5553,3232,5000]
    }

data2 ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [14,23,22,33,32],
    "city" :["bhiwani","kanina","narnaul","hisar" ,"mgarh"],
    "pf"  :[1200,2122,5553,3232,5030]
    }

df_merged = pd.merge([data1,data2] ,on="name" ,how="inner").reset_index
print(df_merged)