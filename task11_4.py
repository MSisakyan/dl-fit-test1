from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.metrics import root_mean_squared_error
import pandas as pd
import numpy as np

# Year, Engine HP, Engine Cylinders, highway MPG, city mpg и Popularity

def final(filename, goal):
    data = pd.read_csv(filename)
    features = data[['Year', 'Engine HP', 'Engine Cylinders',
                     'highway MPG', 'city mpg', 'Popularity']]
    target = data['MSRP']
    features = features.fillna(features.mean())
    features_train, features_test, target_train, target_test = train_test_split(features, target, test_size=0.25, random_state=42)
    model = LinearRegression()
    model.fit(features_train, target_train)
    predict = model.predict(features_test)
    rsmse = root_mean_squared_error(target_test, predict) ** 0.5

    mean_value = target_train.mean()
    debil_precict = [mean_value] * len(target_test)
    debil_rmse = root_mean_squared_error(target_test, debil_precict) ** 0.5
    return(rsmse, debil_rmse, rsmse - debil_rmse)

print(final("data.csv", "MSRP"))