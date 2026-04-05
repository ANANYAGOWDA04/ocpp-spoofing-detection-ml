
import pandas as pd
import pickle

df = pd.read_csv("data/ocpp_dataset.csv")
# Feature Engineering
df["packet_energy_ratio"] = df["packet_size"] / (df["meter_value"] + 1)

df["response_efficiency"] = df["packet_size"] / (df["response_time"] + 1)

df["packet_frequency"] = df["packet_size"] / (df["response_time"] + 5)

print(df.head())

df = pd.get_dummies(df, columns=["message_type"])

X = df.drop("label", axis=1)
y = df["label"]

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

from sklearn.ensemble import IsolationForest

model = IsolationForest(
    n_estimators=200,
    contamination=0.15,
    random_state=42
)

model.fit(X_train)

print("Model trained successfully")

with open("model/ocpp_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved successfully!")


