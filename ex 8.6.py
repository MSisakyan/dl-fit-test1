import pandas as pd

def countries_in_continent(filename, continent):
    with open(filename) as f:
        data = pd.read_csv(f)
        data = data[data['continent'] == continent]
        data.fillna(data.min(), inplace=True)
        data.to_csv('CountryOutput.csv', index=False)
