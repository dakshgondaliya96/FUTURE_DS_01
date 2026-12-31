import pandas as pd
df=pd.read_csv('Sample_-_Superstore.csv',encoding='latin1')
for c in ['Order Date','Ship Date']: df[c]=pd.to_datetime(df[c],format='%m/%d/%Y')
for c in df.select_dtypes(include=['object','string']): df[c]=df[c].str.strip()
df=df[~df.drop(columns='Row ID').duplicated()].copy()
df['Postal Code']=df['Postal Code'].astype(str).str.zfill(5)
df['Year']=df['Order Date'].dt.year
df['Month']=df['Order Date'].dt.strftime('%Y-%m')
df.to_csv('superstore_cleaned.csv',index=False,date_format='%Y-%m-%d')
