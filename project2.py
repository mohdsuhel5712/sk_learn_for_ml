# here we have to predict using a dataset , what a student can gain marks according to 
# the study hours 
#means study/hourse ke basis per marks predict karna
# not calculate 

import pandas as pd 
import numpy as np 
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
from matplotlib import pyplot as plt 
# these are require libaries in this project 
# loading data 
data = pd.read_csv('housing.csv')
# print(data.head()) 
x = data[['latitude']]
y = data['housing_median_age']
# train the model 
model = LinearRegression()
model.fit(x,y)
prediction = model.predict(x)
# valid regression metrices 
mae = mean_absolute_error(y,prediction)
mse = mean_squared_error(y,prediction)
rmse = np.sqrt(mse)

'''
here round() says 
just two number after decimal (.),
'''

print(f"mean absolute error : {round(mae,2)}")
print(f"mean squared  error : {round(mse,2)}")
print(f"reverse of mean squared error : {round(rmse,2)}")

plt.figure(figsize=(10,6))
plt.title('an histogram of the housing data set : ')
plt.scatter(x,y, color='skyblue')
plt.plot(x,prediction,color='red')
plt.xlabel('latitude')
plt.ylabel('housing_median_age')
plt.grid(True)
plt.show()

# now we have to draw , scatter plot + regression line 

new_pred = model.predict([[9]])
print(f"predicted new score for 9 : {new_pred}")

