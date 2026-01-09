import joblib

model = joblib.load('D:/iris stimulate/models/model.pkl')
print(model.predict([[5.1, 3.5, 1.4, 0.2]]))