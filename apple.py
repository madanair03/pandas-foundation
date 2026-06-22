import yfinance as yf
import pandas as pd
apple=yf.Ticker('AAPL')
df=apple.history(period='5y')
print(df.head())
df.to_csv('apple_historical_data.csv')#A WAY TO FETCH ALL HISTORICAL PRICE OF A STOCK
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('apple_historical_data.csv')
df['Date']=pd.to_datetime(df['Date'],utc=True)
df.set_index('Date',inplace=True)#it is used to make date coloumn itno datstamp data type and index
print(type(df.Date[0]))#to check data type of date coloumn\to convert it into timestamp we will use func pd.to_datetime()
print(df.loc['2022-01-03':'2022-02-03',['Low','High','Close']])
print(df.loc['2022-01'].Close.mean())

#reshampling
df.Close.resample('QE').mean().plot(kind='bar')#plot is a func of matplot
plt.show()#its to show the graph


#date_range(if we dont ahve dates)
df=df.drop(columns=['Date'])#intentionally deleted to use dtarange func
rng=pd.date_range(start='06-07-2021',periods=72,freq='B')
df.set_index(rng,inplace=True)
print(rng)
 

#asfreq()(used to fill weekends too)
df=df.asfreq('h',method='pad')
print(df)

#holidays
df=df.drop(columns=['Date'])#intentionally deleted to use dtarange func
from pandas.tseries.holiday import USFederalHolidayCalendar
from pandas.tseries.offsets import CustomBusinessDay
usb=CustomBusinessDay(calendar=USFederalHolidayCalendar())
rng=pd.date_range(start='2021-06-07',periods=len(df),freq=usb)
df.set_index(rng,inplace=True)
print(df)

#for custom holiday
# holidays can be a list of dates or date-like strings to exclude from business days
custom_holidays = ['2021-06-14', '2021-07-05']
b = CustomBusinessDay(weekmask='Sun Mon Tue Wed Thu', holidays=custom_holidays)
rng = pd.date_range(start='2021-06-07', periods=len(df), freq=b)
print(rng)

#TO DATE TIMe
dates=['2022-02-23','Jan 5 2025 14:00:00','01/02/2023','2022.02.03','20220322','abs']
con_dates=pd.to_datetime(dates,errors='coerce',format='mixed')
date=pd.to_datetime('03/04/2006',dayfirst=True)#mm/dd/yyyy eu standards
dt=pd.to_datetime('12!03!2006',format='%d!%m!%Y')
#epoch converter
t=1781256516
ed=pd.to_datetime([t],unit='s')
print(ed)
sdv=ed.view('int64')
print(sdv)

#period and period index
y=pd.Period('2022')#yearly timeperiod
print(y.start_time)
print(y.end_time)
y=pd.Period('2022',freq='M')#monthl timeperiod
print(y.end_time)
y+=1
print(y.end_time)
y=pd.Period('2026',freq='D')#daily timeperiod
print(y.end_time)
y+=1
print(y.end_time)
y=pd.Period('2022 23:00:00',freq='h')#hourly timeperiod
print(y.end_time)
y+=1
print(y.end_time)
y=pd.Period('2022',freq='Q')#QUARTERLY timeperiod
print(y.end_time)
y+=1
print(y.end_time)
Z=pd.Period('2022Q2',freq='Q-JAN')#CUSTOM QUARTERLY timeperiod
print(Z.end_time)
Z.asfreq('M',how='end')
print(Z.end_time)#can do normal arithmetic on two time period of same freq
idx=pd.period_range('2011','2017',freq='Q')
print(idx)
idx=pd.period_range('2011',periods=20,freq='Q')
print(idx)