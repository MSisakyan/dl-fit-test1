from sklearn.cluster import KMeans
import pandas as pd

def cluster_data(filename):
    data = pd.read_csv(filename)
    kmeans = KMeans(n_clusters=3, random_state=42)
    result = kmeans.fit_predict(data)
    return result

print(cluster_data("iris.csv"))