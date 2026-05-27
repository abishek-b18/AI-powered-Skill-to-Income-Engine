import pandas as pd
import pickle

from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier

salary = pd.read_csv("dataset/salary_dataset.csv")
market = pd.read_csv("dataset/market_trends.csv")

X = market[['Current_Demand']]
y = market['Growth_2026_Percent']

model = LinearRegression()

model.fit(X,y)

pickle.dump(
model,
open('models/income_prediction.pkl','wb')
)


X2 = market[['Current_Demand']]
y2 = market['Trend']

recommend = DecisionTreeClassifier()

recommend.fit(X2,y2)

pickle.dump(
recommend,
open('models/recommendation_model.pkl','wb')
)

print("Models saved")