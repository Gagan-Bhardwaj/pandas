import pandas as pd 

data ={

    "name" : ["gagan" ,"rahul" ,"mohan"],
    "age" : [12,23,32],
    "city" :["rewari","kanina","rajgarh"]
    }

df = pd.DataFrame(data)
print(df)
df.to_csv("output.csv",index=False)
df.to_excel("excel_data.xlsx" , index=False)
df.to_json("output.json",index=False)