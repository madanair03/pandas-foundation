import pandas as pd
pd.DataFrame({'yes':[50,21],'no':[131,2]})
print(pd.__version__)
data=[100,2002,300]
series= pd.Series(data,index=['a','b','c'])
print(series)
print(series.loc['c'])
series.loc['c']=231
print(series)
print(series.loc['c'])#by name of index, value is retrieved
print(series.iloc[1])#by integer index, value is retrieved
print(series[series>200])
calories={'day1':1740,"day2":5885,'day3':3802}
series=pd.Series(calories)
print(series)
frame=pd.DataFrame({'yes':[50,21],'no':[131,2]},index=['wmp1','emp2'])
#print(frAME)
#print(frAME.loc['emp2'])
frame['job']=['ake','bhd'] #add coloumn
new_row=pd.DataFrame([{'yes':45,'no':83,'job':'dbj'}],
                     index=['emp3'])
frame=pd.concat([frame,new_row])
print(frame)
#for rowa
new_row=pd.DataFrame([{'yes':45,'no':83,'job':'dbj'},
                      {'yes':37,'no':88,'job':'sjh'}],
                     index=['emp3','emp4'])
frame=pd.concat([frame,new_row])
print(frame)