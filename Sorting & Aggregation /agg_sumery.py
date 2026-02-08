import pandas as pd 

data ={

    "name" : ["gagan" ,"rahul" ,"mohan","kalu" ,"yaar"],
    "age" : [12,23,32,33,32],
    "city" :["rewari","kanina","rajgarh","hisar" ,"mgarh"],
    "pf"  :[1200,2122,5553,3232,5000]
    }

df = pd.DataFrame(data)  

#aggregation means combining multiple values into a single values using function min max avg count sum

# min_age = df["age"].min()  
# print(min_age)
# count_name = df["name"].count()
# print(count_name)

age_sum = df["age"].mean() 
print(age_sum)