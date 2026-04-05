import asyncio
import websockets
import json
import datetime
import random

from detect_attack import detect_attack


SERVER_URI = "ws://localhost:9000"

log_file = "attack_logs.json"


# Function to log packets for Streamlit dashboard
def log_event(packet, status, log_type):

    log = {
        "time": str(datetime.datetime.now()),
        "station_id": packet["station_id"],
        "packet_size": packet["packet_size"],
        "meter_value": packet["meter_value"],
        "response_time": packet["response_time"],
        "status": status,
        "log_type": log_type
    }

    with open(log_file, "a") as f:
        f.write(json.dumps(log) + "\n")


# MITM Proxy logic
async def proxy(websocket):

    async with websockets.connect(SERVER_URI) as server:

        async for message in websocket:

            try:

                data = json.loads(message)

                print("📡 Intercepted packet:", data)

                tampered = False

                # -------------------------------
                # MITM Attack Simulation
                # -------------------------------
                if random.random() < 0.2:   # 20% attack probability

                    print("⚠ MITM ATTACK: Tampering packet!")

                    data["meter_value"] = data["meter_value"] * 0.1
                    data["packet_size"] = data["packet_size"] * 2

                    tampered = True

                # -------------------------------
                # ML Spoofing Detection
                # -------------------------------
                attack = detect_attack(data)

                if attack:

                    print("🚨 Packet blocked")

                    # Log spoofing attack
                    log_event(data, "Attack Detected", "Spoofing Attack")

                    continue

                # -------------------------------
                # Logging normal or tampered
                # -------------------------------
                if tampered:
                    log_event(data, "Normal", "MITM Tampering")
                else:
                    log_event(data, "Normal", "Normal Traffic")

                # Forward packet to central server
                await server.send(json.dumps(data))

                response = await server.recv()

                await websocket.send(response)

            except Exception as e:

                print("⚠ Proxy error:", e)

                await websocket.send("ERROR")


# Start proxy server
async def main():

    server = await websockets.serve(proxy, "localhost", 8000)

    print("🛡 MITM Proxy running on ws://localhost:8000")

    await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())