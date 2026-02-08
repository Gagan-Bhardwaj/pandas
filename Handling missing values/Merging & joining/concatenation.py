#Concatenation means joining DataFrames one after another
#(either row-wise or column-wise).

import pandas as pd

data1 = {
    "Id" : [1,2,3],
    "Name" : ['Gagan','Mohit','Sohit']
}
data2 = {
    "Id" : [5,4,6],
    "Name" : ['Ram','Shyam','Jija']
}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)

df_concate = pd.concat([df1,df2] , axis=1 ,ignore_index=True)
print(df_concate)