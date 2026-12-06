import pandas as pd
path =r"c:\Users\ADMIN\Downloads\ChicagoCensusData.csv"
df =pd.read_csv(path)
#print(df.head)   
        ##ANALYSING DATA IN PYTHON
print("The DataTypes of each column values")
print(df.dtypes)
#Getting the statistical data of each column
print(df.describe(include='all'))
#To et a more concise information about te dataset we use info() method
print(df. info())

