import pandas as pd
from sklearn.preprocessing import LabelEncoder

# read csv
data = pd.read_csv('sample.csv')

# copy data
data_label = data.copy()

# make encoder object
obj = LabelEncoder()

# encode Gender column
data_label['gender_encoded'] = obj.fit_transform(data_label['Gender'])

# encode Passed column
data_label['passed_encoded'] = obj.fit_transform(data_label['Passed'])

# print result
print("\n data encode : ....\n")
# print(data_label)
# i.e is the example of the label encoded 

# print(data_label[['Name','Gender','gender_encoded','Passed','passed_encoded']])

# one_hot encoded 
df_encoded = pd.get_dummies(data_label,columns=['City'])
print('\n ont_hot endoed (City)')
print(df_encoded)  # here we have boolean values 
# we have to convert into numbers 
df_encoded = df_encoded.replace({True:1, False:0})
df_encoded = df_encoded.replace({True:1,False:0})
print(df_encoded)