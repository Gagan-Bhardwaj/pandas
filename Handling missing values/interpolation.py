#IN THIS WE DISCUSS ABOUT INTERPOLATION IS ASSIGN THE ASIMATED VALUES

import pandas as pd

data = {
    "time" : [1,2,3,4,5],
    "value" : [10,None,30,40,None]
}

df = pd.DataFrame(data)
print(df)

# df["value"] = df["value"].interpolate(method="linear",axis=0)
# print(df)

df["value"] = df["value"].interpolate(method="linear")
print(df)
