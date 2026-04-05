import pickle
import pandas as pd

# Load trained model
with open("model/ocpp_model.pkl", "rb") as f:
    model = pickle.load(f)

print("✅ Detection model loaded")

# EXACT order from model.feature_names_in_
FEATURE_ORDER = [
    "station_id",
    "packet_size",
    "meter_value",
    "response_time",
    "packet_energy_ratio",
    "response_efficiency",
    "packet_frequency",
    "message_type_MeterValues",
    "message_type_StartTransaction",
    "message_type_StopTransaction"
]


def detect_attack(packet):

    # recreate engineered features (same as training)
    packet_energy_ratio = packet["packet_size"] / (packet["meter_value"] + 1)

    response_efficiency = packet["meter_value"] / (packet["packet_size"] + 1)

    packet_frequency = 1 / (packet["response_time"] + 1)

    data = {
        "station_id": packet["station_id"],
        "packet_size": packet["packet_size"],
        "meter_value": packet["meter_value"],
        "response_time": packet["response_time"],
        "packet_energy_ratio": packet_energy_ratio,
        "response_efficiency": response_efficiency,
        "packet_frequency": packet_frequency,
        "message_type_MeterValues": packet["message_type_MeterValues"],
        "message_type_StartTransaction": packet["message_type_StartTransaction"],
        "message_type_StopTransaction": packet["message_type_StopTransaction"]
    }

    df = pd.DataFrame([data])

    # force correct feature order
    df = df[FEATURE_ORDER]

    prediction = model.predict(df)

    if prediction[0] == -1:
        print("⚠ Spoofing Attack Detected")
        return True
    else:
        print("✅ Normal Charging Communication")
        return False
