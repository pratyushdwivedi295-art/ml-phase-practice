import pandas as pd

#from oder.csv file
# import os
# file_path = os.path.join(os.path.dirname(__file__), "orders.csv")
# df = pd.read_csv(file_path)
# print(df)   

#manually creating a dataframe
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["New York", "Los Angeles", "Chicago"]
}
df = pd.DataFrame(data)
print(df)
