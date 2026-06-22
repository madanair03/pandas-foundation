import pandas as pd
df=pd.read_csv("data.csv",index_col='Name')
print(df)#only print first and last 5 rows
print(df.to_string())#for all rows
df=pd.read_json("data.json")
print(df)#only print first and last 5 rows
print(df.to_string())#for all rows#for jsop file
#SELECTION BY COLOUMN
print(df['Name'])#for 5 rows start and end
print(df['Name'].to_string())#for all rows
print(df[['Name','Height','Weight']].to_string())

#SELECTION BY ROW/S
print(df.loc['Charizard':'Blastoise',['Height','Weight']])
print(df.iloc[0:12:2,0:3])
pokemon=input('enter the name of the pokemon')
try:
    print(df.loc[pokemon])
except KeyError:
   print(f'{pokemon} is not found')

#filtering=keeping the rows which satisfies the condition
tallpokemon=df[df['Height']>=2]
heavypokemon=df[df['Weight']>=100]
waterpokemon=df[(df['Type1']=='Water')|(df['Type2']=='Water')]
firepokemon=df[(df['Type1']=='Fire')&
               (df['Type2']=='Flying')]
print(firepokemon.to_string())

#AGGREGATIVE FUNTIONS
#for whole dataframe
print(df.mean(numeric_only=True))#shows only those coloumbs which are numeric
print(df.sum(numeric_only=True))
print(df.min(numeric_only=True))
print(df.count())

#single coloumn
print(df['Height'].mean())#shows only those coloumbs which are numeric
print(df['Height'].sum())
print(df['Height'].min())
print(df['Height'].count())

group=df.groupby('Type1')
print(group['Height'].mean())

#DATA CLEANING

#1.drop irrelevent coloums
df=df.drop(columns=['Legendary','No'])


#2.handle missing data
df=df.dropna(subset=['Type2'])
df['Type2']=df['Type2'].fillna('None')

#fix inconsistence values
df['Type1']=df['Type1'].replace({'Grass':'GRASS','Fire':'FIRE'})

#Standardize text
df['Name']=df['Name'].str.lower()#as we are using name as index so name will not work here

#fix data types
df['Legendary']=df['Legendary'].astype(bool)

#remove duplictae 
df=df.drop_duplicates()


#map()funtion
legendary_mapping={1:'a lengendary pokemon',
                   0:'not a legendary pokemon'}
df['legendary']=df['Legendarid'].map(legendary_mapping)
print(df)
