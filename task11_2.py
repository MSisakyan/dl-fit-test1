from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pandas as pd

def fit_and_predict(features_train, features_test, target_train, target_test):
    model = LinearRegression()
    model.fit(features_train, target_train)
    result = model.predict(features_test)
    return result

data = pd.read_csv('Real estate.csv')
target = data['Y house price of unit area']
features = data.drop('Y house price of unit area', axis=1)

print(fit_and_predict(*train_test_split(features, target, test_size=0.25, random_state=42)))