import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

df = pd.read_csv(r'heart.csv')

X = df.drop('target',axis=1)
Y= df['target']

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)

C=0.1
solver = 'lbfgs'
penalty = 'l2'
model = LogisticRegression(C=C, solver=solver, penalty=penalty, max_iter=1000)
model.fit(X_train, Y_train)

Y_pred = model.predict(X_test)

model_filename = "logistic_regression_model.pkl"
joblib.dump(model, model_filename)
print(f"Model saved as {model_filename}")

