import pandas as pd
df=pd.read_csv('fac.csv',index_col='Date')
df['prev date price']=df['Price'].shift(1)
df['1 day change']=df['Price']-df['prev date price']
df['5 days % return']=(df['Price']-df['Price'].shift(5))*100/df['Price'].shift(5)
df=df['Price']
df.index=pd.date_range(start='15-Aug-17',periods=10,freq='B')

print(df)