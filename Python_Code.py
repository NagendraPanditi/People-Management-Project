import pandas as pd
from sqlalchemy import create_engine
data = pd.read_csv('People_Management_Analysis_Normal.csv')

#explore data
print(data.head())
print(data.info())
print(data.isnull().sum())


#clean the data
data.drop_duplicates(inplace = True)  #remove duplicates
data.fillna({'Salary':data['Salary'].median()}, inplace = True)  #replace missing Salary values with median valuess 
data['Gender'] = data['Gender'].str.title()    #Convert all genders names in title case
data['Age_Group'] = pd.cut(data['Age'], bins=[18, 25, 35, 45, 60, 100], labels=['18-25','26-35','36-45','46-60', '60+'])  #Create age groups

data.to_csv("people_Managemnet_Cleaned_DataSet.csv", index = False)


#load the data to SQL 
Engine = create_engine('mysql+pymysql://root:Naagendra%40001@localhost/People_management_db')  #create databes in MySQL
data.to_sql('People_Data', con=Engine, if_exists='replace', index = False) #upload the cleaned data frame in table name of people_data

data_sql = pd.read_sql("SELECT * FROM people_data; ", con = Engine)
print(data_sql.head())
print(data_sql.shape)