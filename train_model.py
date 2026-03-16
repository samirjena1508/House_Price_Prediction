import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import joblib

data = pd.read_csv("house_data.csv")

data['bhk'] = data['size'].str.split().str[0].astype(float)

data['total_sqft'] = pd.to_numeric(data['total_sqft'], errors='coerce')

data = data.dropna()


X = data[['total_sqft','bath','bhk']]
y = data['price']


X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=10)


model = LinearRegression()
model.fit(X_train,y_train)


joblib.dump(model,"model.pkl")

print("Model trained successfully")