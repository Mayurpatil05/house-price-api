import pandas as pd 
from sklearn.linear_model import LinearRegression
import joblib

data={'Square_Feet':[1000,1500,2000,2500,3000,3500],
      'Bedrooms':[2,3,3,4,4,5],
      'Price_k':[200,320,450,580,700,850]
      }

df=pd.DataFrame(data)

X=df[['Square_Feet','Bedrooms']]
Y=df['Price_k']

model=LinearRegression()
model.fit(X,Y)

print("Model trained successfully.")
print(f"R-squared score on training data:{model.score(X,Y):4f}")

joblib.dump(model,'model.pkl')
print("\nModel saved as 'model.pkl'. Ready for deployment!")

print(f"Prediction for (1800 sq ft,3 bedrooms):{model.predict([[1800,3]])[0]:.2f}k USD")