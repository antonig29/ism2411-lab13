#Exercise 1:Load it

import pandas as pd

df = pd.read_csv('data/retail_sales.csv')
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

#Exercise 2:Filter by region

south = df[df['region'] == 'South']
print(len(south))
print(south.head())

#Exercise 3:Top 5 revenue

top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)


#Exercise 4:Two condition filter

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

