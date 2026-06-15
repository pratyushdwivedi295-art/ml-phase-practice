import pandas as pd
df =pd.read_csv('https://raw.githubusercontent.com/justmarkham/DAT8/master/data/chipotle.tsv', sep='\t')
print(df.head())
print(df.shape)
print(df.dtypes)
print(df.describe())
print(df.isnull().sum())
print(df.columns)

# Section 3 - Cleaning data
print(df.isnull().sum())
df = df.dropna(subset=['choice_description'])
print(df.shape)

# Section 4 - Selecting data
print(df['item_name'])
print(df[['item_name', 'quantity', 'item_price']])
print(df[df['quantity'] > 1])

# Section 5 - Grouping
print(df.groupby('item_name')['quantity'].sum())