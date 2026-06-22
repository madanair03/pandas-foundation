 
import pandas as pd
df=pd.read_csv('walmart.csv') 
df.set_index('Line Item',inplace=True)
df=df.T
df.index=pd.PeriodIndex(df.index,freq='Q-JAN')
df['start_date']=df.index.map(lambda x: x.start_time)
df['end_date']=df.index.map(lambda x: x.end_time)
print(df.to_string())