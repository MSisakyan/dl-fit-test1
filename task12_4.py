from sklearn import preprocessing
import pandas as pd

def table_preprocessing(filename):
    data = pd.read_csv(filename)
    le = preprocessing.LabelEncoder()
    data.drop(["Booking_ID"], axis=1, inplace=True)

    colums = list(data.columns)
    for col in colums:
        data[col] = data[col].fillna('missing')
        data[col] = le.fit_transform(data[col].astype(str))

    y = data["booking_status"]
    x = data.drop(["booking_status"], axis=1)

    return x, y