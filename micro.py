import pandas as pd
df=pd.read_csv('microsoft_stockprice.csv',header=1,index_col='Date Time',parse_dates=True)
df=df.tz_localize(tz='US/Eastern')#change time zone if no time line
df=df.tz_convert(tz='Europe/Berlin')#chnage to another time zone
df.index=df.index.tz_convert(tz='Asia/Kolkata')
rng=pd.date_range(start='1/1/2017',periods=10,freq='h',tz='Europe/London')
from pytz import all_timezones
print(all_timezones)

print(rng)