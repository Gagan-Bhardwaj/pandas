import pandas as pd

data1 = {
    "Serial" : [11,12,13,14,15],
    "Name" :['Gagan','Rahul','Mohit','Sohit','Rohan'],
    "Village" : ['Gomli','Bhojawas','Mori','Rambas','Bhokha']
}

data2 = {
    "Serial" : [11,10,13,14,15],
    "Order" :['Watch','Pent','Saree','FaceWash','Touthpaste'],
    "Order_id" :[1,2,3,4,5]

}

df1 = pd.DataFrame(data1)
df2 = pd.DataFrame(data2)


merge_data = pd.merge(df1,df2 ,on="Serial",how="left")
print(merge_data)