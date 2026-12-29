# House pricing prediction

import pandas as pd
from sklearn.linear_model import LinearRegression


data={
     'Area':[5,8,10,15,20,22,30],
     'Bedrooms':[6,10,15,20,25,30,40],
     'Price':[20000,30000,40000,50000,60000,70000,80000]
}

df=pd.DataFrame(data)

#features
X=df[['Area','Bedrooms']]  

#Target
Y=df['Price']

print("Features")
print(X)

print("Target")
print(Y)


#Createmodel
model= LinearRegression()

#Train Model 
model.fit(X,Y)

print("\nModel trained successfully")

#Take input from user 
Area=float(input("Enter the area Of the House :" ))
Bedrooms=float(input("Enter the Count of the Bedrooms : "))

#prepair User input 

user_data=pd.DataFrame({
    'Area': [Area],
    'Bedrooms': [Bedrooms]
})

#Predict House price 

prediction=model.predict(user_data)

print("\nPredicted House Price:", prediction[0])

