import asyncio
import websockets
import json
import random

URI = "ws://localhost:8000"

MESSAGE_TYPES = [
    "MeterValues",
    "StartTransaction",
    "StopTransaction"
]

async def charging_station():

    async with websockets.connect(URI) as websocket:

        while True:

            message_type = random.choice(MESSAGE_TYPES)

            packet = {
                "station_id": random.randint(1,10),
                "packet_size": random.randint(200,1000),
                "meter_value": random.randint(10,80),
                "response_time": random.randint(1,10),

                # encoded message type (required by ML model)
                "message_type_MeterValues": 1 if message_type=="MeterValues" else 0,
                "message_type_StartTransaction": 1 if message_type=="StartTransaction" else 0,
                "message_type_StopTransaction": 1 if message_type=="StopTransaction" else 0
            }

            message = json.dumps(packet)

            print("Sending packet:", message)

            await websocket.send(message)

            response = await websocket.recv()

            print("Server response:", response)

            await asyncio.sleep(2)

asyncio.run(charging_station())