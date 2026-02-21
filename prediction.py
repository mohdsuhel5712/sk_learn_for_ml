# project is : predict the numbers 
# based on the superwised learning 

# it is same as Matplotlib that provide us various types of the plot , 
# like : bar , chart , pie , dotted , etc .

from sklearn.linear_model import LinearRegression

model = LinearRegression() #model = obj
# create data from traing 
x = [[2],[4],[6],[8],[10]] # 2d array 
y = [50,60,75,85,100]

# hounrs = int(input('enter how many hours are you practucing '))
# # fit() for traing and used to predict the answer  
# model.fit(x,y)
# predicted_marks = model.predict([[hounrs]])

# print(f"based on your learning {hounrs} your score around {predicted_marks}")

from sklearn.linear_model import LogisticRegression

a =[[1],[2],[3],[4],[5]]
b = [0,0,1,1,1]

# same as the linearregration
model = LogisticRegression()
# hour = int(input('enter any number / hours '))
# model.fit(a,b)
# predict = model.predict([[hour]])[0]
# print(f'predicted result yes/no{predict}')

# if predict == 1:
#       print(f"you are likely to pass..")
      
# else:
#       print(f"you never pass ..")


# 3 third 
from sklearn.neighbors import KNeighborsClassifier

# Training data
x = [
      [180, 7],
      [200, 7.5],
      [220, 8],
      [240, 8.5],
      [260, 9],
      [280, 9.5]
]

y = [0, 0, 0, 1, 1, 1]

# Create model
model = KNeighborsClassifier(n_neighbors=3)
model.fit(x, y)

# Infinite loop
# while True:
#     try:
      #   weight = float(input("Enter the weight of the fruit in gm: "))
      #   size = float(input("Enter the size of the fruit in cm: "))

      #   predict = model.predict([[weight, size]])[0]

        # Prediction result
      #   if predict == 0:
      #       print("✅ This is an apple")
      #   else:
      #       print("❌ This fruit is not an apple")

      #   print("-" * 30)

#     except ValueError:
#         print("Please enter valid numbers!")


# where aas 0 = indicates the apply and 1= indicates the orange 
# all these three 1. LinearRgration ,2. LogisticRegration , 3. KneibghorClassifier
# works in the same phase 

# 4. one is DecisionTreeClasifier
from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()

x = [
      [7,2], #apple
      [8,3], #apple
      [9,8], #orange
      [10,9]
]
y = [0,0,1,1]
model.fit(x,y)  #use fit to to train the model from user exixting data

size = float(input('enter the fruit size in cm : '))
shade= float(input("enter the shade of the colour in range (1-10)"))

predict = model.predict([[size,shade]])[0] #predict is used to predict the result (what you can learn from the project )

if predict== 0:
      print(f"apple")
else:
      print('orange')

















# class suhail:
#       def add(__self__):
#             print('hellow')
#       def hellow(__self__,a,b):
#             add = a+b
#             print(f"result: {add}")
            
# obj = suhail()
# obj.add()
# obj.hellow(20,20)


# example of the opps
# 1.absatraction 
# 2 encapsulation 
# 3 inheritance 
# 4 , polymorphisum

# class A:
#       def printa(__self__):
#             print("A class ")
            
# class B(A):
#       def printb(__self__):
#             print('B class ')
# class C(B):
#       def printc(__self__):
#             print("C class ")
# print('\n example of the inheritance in python ....')
# obj = C()
# obj.printc()
# obj.printa()
# obj.printb()
      