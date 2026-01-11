import numpy as np
import pandas as pd

similarity = np.load("similarity.npy")
df = pd.read_csv("movie.csv")

def Recommender(movie, k):
    l = []
    idx = df[df["title"] == movie].index[0]
    k_top = sorted(
        list(enumerate(similarity[idx])),
        reverse=True,
        key=lambda x: x[1]
    )[1:k+1]

    for i in k_top:
        l.append(df.iloc[i[0]]["title"])

    return l