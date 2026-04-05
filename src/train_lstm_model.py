import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense


# Load dataset
df = pd.read_csv("data/ocpp_dataset.csv")

# Feature engineering
df["packet_energy_ratio"] = df["packet_size"] / (df["meter_value"] + 1)
df["response_efficiency"] = df["packet_size"] / (df["response_time"] + 1)
df["packet_frequency"] = df["packet_size"] / (df["response_time"] + 5)

# Convert message type
df = pd.get_dummies(df, columns=["message_type"])

# Split features and labels
X = df.drop("label", axis=1)
y = df["label"]

# Normalize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Convert to sequences
X_scaled = X_scaled.reshape((X_scaled.shape[0], 1, X_scaled.shape[1]))

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Build LSTM model
model = Sequential()

model.add(LSTM(64, input_shape=(X_train.shape[1], X_train.shape[2])))
model.add(Dense(32, activation="relu"))
model.add(Dense(1, activation="sigmoid"))

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

# Train model
model.fit(X_train, y_train, epochs=10, batch_size=32)

# Save model
model.save("model/lstm_ocpp_model.h5")

print("LSTM model trained and saved")