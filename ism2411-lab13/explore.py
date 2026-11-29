#Reflection
#1) A boolean filter checks whether a condition is true or false for each row.
#2) single brackets give u a single column of values and the double brackets give you a data table.
#3) Pandas lets you do the same thing with new data on excel you would have to put the formula everytime but on pandas you just change the file and run it again.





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

#Exercise 5:A new column

df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

#Exercise 6: Unique values

print(df['region'].unique())
print(df['region'].value_counts())

#Exercise 7:Select columns

subset = df[['region', 'product', 'revenue']]
print(subset.shape)

#Exercise 8: Save

df.to_csv('data/explored.csv', index=False)