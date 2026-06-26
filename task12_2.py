from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import pandas as pd

def train_lr(filename):
    data = pd.read_csv(filename)
    lr = LogisticRegression()
    y = data["Survived"]
    x = data.drop(["Survived"], axis=1)

    X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)

    lr.fit(X_train, y_train)
    y_pred = lr.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    return accuracy

train_lr("titanic_encoded.csv")