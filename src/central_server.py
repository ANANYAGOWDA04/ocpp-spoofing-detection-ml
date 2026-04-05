import asyncio
import websockets


async def handle_connection(websocket):
    print("⚡ Charging station connected")

    async for message in websocket:
        print("Received:", message)

        await websocket.send("ACK")


async def main():
    server = await websockets.serve(
        handle_connection,
        "localhost",
        9000
    )

    print("✅ Central Server Running on ws://localhost:9000")

    await server.wait_closed()


if __name__ == "__main__":
    asyncio.run(main())