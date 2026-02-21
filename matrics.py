'''
Docstring for matrics
model.matrics

gives you : model accuracy 
it is used for scoring just result (means ) : how good oor bad your model predict ,
'''
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score

# from sklean.metrics import all these (methords)
y_true = [1,0,1,1,0,1]
y_pred = [1,0,1,0,1,0]

# print('accuracy score:',accuracy_score(y_true,y_pred))
# print('precision score  :',precision_score(y_true,y_pred))
# print('recall score :',recall_score(y_true,y_pred))
# print('f1 score  :',f1_score(y_true,y_pred))

# sililarly we have to work with the confusion metrics 

from sklearn.metrics import confusion_matrix

y_true  = [1,1,0,0,1,0,1,0]
y_pred =  [1,0,0,1,1,0,1,1]

# print(confusion_matrix(y_true,y_pred))

# now we have to move towards the MAE / MSE / RMSE 
# 1. MEAN ABSOLUTE ERROR [take the mistake differences , remove the minus sign ,add , dicide ,on average ]
# 2. MEAN SQUARED ERROR [mistake squre them , add , dicide with total ]
# 3 . ROOT MEAN SQUARED ERROR []

from sklearn.metrics import mean_absolute_error , mean_squared_error
import numpy as np 

# real_score
real_score = [90,60,80,100]
# machine predicted error 
predicted_score = [85,70,90,50]

# mean_absolute_error
mae = mean_absolute_error(real_score,predicted_score)
# mean_squared_errror
mse = mean_squared_error(real_score,predicted_score)

# again convert mse in actual data 
rmse = np.sqrt(mse)

print("MAE : on average of by : ",mae)
print("MSE : squared mistake value  : ",mse)
print("RSME : final realistic error  : ",rmse)

