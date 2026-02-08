#Info is used to summerise the data set

import pandas as pd

df = pd.read_excel("excel_data.xlsx")
print(df.info())