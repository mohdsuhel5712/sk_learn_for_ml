# import all the required libarries 
import numpy as np 
import pandas as pd 
from sklearn.linear_model import LinearRegression,LogisticRegression
from sklearn.metrics import mean_absolute_error,mean_squared_error
from matplotlib import pyplot as plt 

data = pd.read_csv('sample.csv')
# than we have to pass the columns as 2D 
x = data[['Hours']]
y = data ['Score']
# create an object of the 
model = LinearRegression()
model.fit(x,y)
predict_score = model.predict(x)
# evaluate 
mae = mean_absolute_error(y,predict_score)
mse = mean_squared_error(y,predict_score)

plt.title('scatter plot : ')
plt.scatter(x,y)
plt.show()
rmse = np.sqrt(mse)
# print the result 
print(f"mean absolute erro is : ",mae)
print(f"mean squared erro is : ",mse)
print(f"reverse mean squared erro is : ",rmse)

# new_hour = float(input('enter a hours : '))
# new_pred = model.predict(new_hour)
# print(f"the {new_hour} is score : {new_pred}")
new_pred = model.predict([[7]])
print(f"new prediction for the : 7 hours : {new_pred}")