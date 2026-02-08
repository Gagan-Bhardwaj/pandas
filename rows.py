import pandas as pd

df = pd.read_excel("SampleSuperstore.xlsx")

print('It is head')
print(df.head(10))

print('It is tail')
print(df.tail(10))


