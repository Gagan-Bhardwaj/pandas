import pandas as pd

data = {
    "age" : [12,23,33,32,32,32],
    "pf" : [1111,2122,1212,1212,2221,2221]
}


df1 = pd.DataFrame(data , index= [1,0]) 
print(df1)

# print(df1.sort_values(by="age",ascending=False))