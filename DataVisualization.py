import pandas as pd
import numpy as np

file_path = r"C:\Users\ADMIN\Downloads\undesa_pd_2015_migration_flow_totals.xlsx"
df_file = pd.read_excel(file_path, skiprows= range(16))
# print(df_file.head())
# print(df_file.info())
# print(df_file.describe())
#print(df_file.columns)
df_file.set_index('CntName', inplace= True)
df_file.columns = list(map(str, df_file.columns))
print(df_file[['Criteria', ']2000']])
