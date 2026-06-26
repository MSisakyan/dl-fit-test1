from sklearn.model_selection import train_test_split
import pandas as pd


def split_data(file_name, target_variable):
    data = pd.read_csv(file_name)

    target = data[target_variable]
    features = data.drop(target_variable, axis=1)

    features_train, features_test, target_train, target_test = train_test_split(features, target, test_size=0.25, random_state=42)
    return [features_train, features_test, target_train, target_test]

print(split_data("Real estate.csv", "Y house price of unit area"))