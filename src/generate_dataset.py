import pandas as pd
import random

data = []

# Generate normal charging traffic
for i in range(5000):
    station_id = random.randint(1,20)
    packet_size = random.randint(400,500)
    meter_value = round(random.uniform(0,10),2)
    response_time = random.randint(20,30)
    message_type = random.choice([
        "StartTransaction",
        "MeterValues",
        "StopTransaction"
    ])
    
    label = 0

    data.append([
        station_id,
        packet_size,
        meter_value,
        response_time,
        message_type,
        label
    ])


# Generate spoofing attacks
for i in range(1000):
    station_id = random.randint(1,20)
    packet_size = random.randint(800,1200)
    meter_value = round(random.uniform(20,100),2)
    response_time = random.randint(1,10)
    message_type = random.choice([
        "StartTransaction",
        "MeterValues",
        "StopTransaction"
    ])
    
    label = 1

    data.append([
        station_id,
        packet_size,
        meter_value,
        response_time,
        message_type,
        label
    ])


df = pd.DataFrame(data, columns=[
    "station_id",
    "packet_size",
    "meter_value",
    "response_time",
    "message_type",
    "label"
])

df.to_csv("data/ocpp_dataset.csv", index=False)

print("Dataset generated successfully!")