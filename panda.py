import pandas as pd 

data = {
      'name':['aman','suhail','mohd','ushan','arslan'],
      'age':[23,None,30,None,10],
      'salary':[20000,3000,None,None,10000]
}

print("original data without applying pandas dataframne : ",data)

print()
df= pd.DataFrame(data)


print("\n after applyonh data framme in pandas python library : ",df)
# apply filters on data  i.e the example of the mising value how you can find 
print(df.isnull().sum())

# deop the column if it one or more missing values \
df_null = df.dropna()
print(df_null)

# suppose we want to fill these blank areas using pandas 
df['age'].fillna(df['age'].mean(),inplace=True)
# same as for the salary column 
df['salary'].fillna(df['salary'].mean(),inplace=True)

# after filling values 
print(df)

# how percntage of data has been missing 
print(df.isnull().mean()*100)


