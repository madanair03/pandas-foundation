import pandas as pd
numpy_df=pd.read_csv('apple_historical_data.csv')
arrow_df=pd.read_csv('apple_historical_data.csv',engine='pyarrow',dtype_backend='pyarrow')
print(numpy_df.info())
print(arrow_df.info())