from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
connected = []

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connected.append(websocket)
    try:
        while True:
            message = await websocket.receive_text()
            for client in connected:
                await client.send_text(message)
    except WebSocketDisconnect:
        pass
    finally:
        connected.remove(websocket)