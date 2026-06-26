from sklearn import preprocessing
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier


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

    return [x, y]

def hotel_booking_analyze(lst):
    x, y = lst
    X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=42)
    lr = LogisticRegression()
    nkc = KNeighborsClassifier()
    dtc = DecisionTreeClassifier()
    lr.fit(X_train, y_train)
    nkc.fit(X_train, y_train)
    dtc.fit(X_train, y_train)

    lr_pred = lr.predict(X_test)
    nkc_pred = nkc.predict(X_test)
    dtc_pred = dtc.predict(X_test)

    lr_score = recall_score(y_test, lr_pred)
    nkc_score = recall_score(y_test, nkc_pred)
    dtc_score = recall_score(y_test, dtc_pred)
    result = f"1. Бинарная логистическая регрессия : {lr_score} \n2. k ближайших соседей : {nkc_score} \n3. Дерево решений : {dtc_score}"
    return result

print(hotel_booking_analyze(table_preprocessing("hotel_reservations.csv")))