from ucimlrepo import fetch_ucirepo

dataset = fetch_ucirepo(id=350)

X = dataset.data.features
y = dataset.data.targets

import pandas as pd

df = pd.concat([X,y], axis=1)

df.to_csv("data/raw/credit_default.csv", index=False)

print("Dataset downloaded")
print(df.shape)
print(df.head())