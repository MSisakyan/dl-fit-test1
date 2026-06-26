import pandas as pd
from sklearn.preprocessing import LabelEncoder


def encode_df(filename):
    data = pd.read_csv(filename)
    le = LabelEncoder()

    data = data.drop(['PassengerId', 'Name'], axis=1)
    categorical_cols = ['Pclass', 'Sex', 'Ticket', 'Cabin', 'Embarked']

    for col in categorical_cols:
        data[col] = data[col].fillna('missing')
        data[col] = le.fit_transform(data[col].astype(str))
    return data

print(encode_df('titanic.csv'))