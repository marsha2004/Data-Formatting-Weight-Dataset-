

#PANDAS SERIES
import pandas as pd

Aseries=["Name","Place","Animal"]
result=pd.Series(Aseries)
print(result)

import pandas as pd
data=pd.read_csv("C:/Users/HASAN ENTERPRISES/Desktop/data.csv.csv")
print(data.to_string())


#will not work unless the file is a json file
import pandas as pd
data=pd.read_json(r"C:\Users\HASAN ENTERPRISES\Desktop\data.json")
print(data)


#summarize data
data.describe()
data.corr
data['Duration'].value_counts()
data.groupby('Pulse').agg({'Calories': ['mean', 'sum', 'max']})



data.head(3)
data.tail(3)

#To read specific coloumns
data.Date
data['Maxpulse']

#To read specific row and coloumn
data.loc[0:9,['Date','Pulse','Calories']]
data.iloc[0:5,0:]

#To read specific rows
multifilter = data[(data['Pulse'] > 100) & (data['Calories'] < 380)]
print(multifilter)


#Sorting Values
data.sort_values(by='Date')
#Sort in descending
data.sort_values(by='Date',ascending=False)
#Sort by index
data.sort_index(ascending=False)


#Dropping Null Values
dropped=data.dropna()
print(dropped)


#Checking for duplicate values
print(data.duplicated())
data.drop_duplicates()


#Handling missing data 
data.isna()
data.fillna(0)
data.dropna()

#Concatenation of dataframes
data1 = pd.DataFrame({'Name': ['Ahmed', 'Farah','Hamza'], 'Age': [30, 22, 66]})

data2 = pd.DataFrame({'Gender': ['M', 'F','M'],'Status': ['Single', 'Married', 'Married']})

result = pd.concat([data1, data2], axis=1)
print(result)




