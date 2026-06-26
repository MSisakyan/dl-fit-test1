from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.metrics import root_mean_squared_error
import pandas as pd


def get_r2_rmse(filename, goal):
    data = pd.read_csv(filename)
    target = data[goal]
    features = data.drop(goal, axis=1)
    features_train, features_test, target_train, target_test = train_test_split(features, target, test_size=0.25, random_state=42)
    model = LinearRegression()
    model.fit(features_train, target_train)
    predict = model.predict(features_test)
    r2 = r2_score(target, predict)
    mean_squared_error = root_mean_squared_error(target, predict)
    return [r2, mean_squared_error]

    # model = LinearRegression()
    # model.fit(features_train, target_train)
    # result = model.predict(features_test)
    # return result