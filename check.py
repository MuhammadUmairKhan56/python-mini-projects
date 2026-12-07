import pandas as pd
a =pd.read_excel("D:\prictrice or task items\practice_sales_data.xlsx")
print(a.shape)
print(a.size)
print(a['Name'])
print(a.loc[0,'Item'])
print(a.loc[0,'Price'])
print(a.iloc[1,3])
print(a[a['Region'] == 'East'])
print(a[a['Region'].isin('East','West')]) why not run
print(a[a['Price'] >= 1000])
print(a['Name'].str.contains("Kam"))
print(a.sort_values (by= 'Name'))

# clas 3 "INdexing in python"
a =pd.read_excel("D:\prictrice or task items\practice_sales_data.xlsx",index_col= "Name")
a.reset_index(inplace= True)
print(a)

# Class 4 "Group_by and Aggregation"
group_by_frame = a.groupby('Method')
print (group_by_frame.mean()) why this not run 















