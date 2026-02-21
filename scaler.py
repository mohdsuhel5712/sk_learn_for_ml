# from sklearn.preprocessing import StandardScaler,MinMaxScaler

# obj = StandardScaler
# xscaled = obj.fit_transform()


# scaler = MinMaxScaler()
# xscaled = scaler.fit_transform

import pandas as pd 
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split

data = {
      'studyhours':[1,2,3,4,5],
      'testscore':[40,60,80,100,120]
}

# convert it into pandas dataframe 
df = pd.DataFrame(data)
scaler = StandardScaler()
scaler = scaler.fit_transform(df)
print(f"scaler means standard scaler : { scaler}")

print('standard scaler outputv : ...')
# print(pd.DataFrame(scaler,columns=['studyhours','testscore']))

minmax_scaler = MinMaxScaler()
minmax_scaler = minmax_scaler.fit_transform(df)
print('\n min max scaled output : \n')
# print(pd.DataFrame(minmax_scaler,columns=['studyhours','testscore']))

# 
x = df[['studyhours']]
y = df[['testscore']]
# here we have to predict the output 
x_train , x_test , y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)
# print("traing data : ",x_train)
# print('\n')
# print('testing data : ',x_test)

# print("traing data : ",y_train)
# print('\n')
# print('testing data : ',y_test)

# df = pd.read_csv('sample.csv')


# df['new_column'] = df['Name'] + df['City']
# print(df)
# df = pd.get_dummies(df,columns=['Passed'])
# df = df.replace({True:1,False:0})
# print(f' new dataframe : { df}')

