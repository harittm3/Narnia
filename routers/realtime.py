import json
from itertools import count
from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()
connected = {}
positions = {}
new_id = count(1)

async def broadcast(message):
    for client in list(connected.values()):
        try:
            await client.send_text(json.dumps(message))
        except Exception:
            pass

@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    player_id = next(new_id)
    connected[player_id] = websocket
    positions[player_id] = {"x": 100, "y": 100}

    try:
        await websocket.send_text(json.dumps(
            {"type": "welcome", "id": player_id, "players": positions}))
        await broadcast({"type": "move", "id": player_id, **positions[player_id]})

        while True:
            data = json.loads(await websocket.receive_text())
            positions[player_id] = {"x": data["x"], "y": data["y"]}
            await broadcast({"type": "move", "id": player_id, **positions[player_id]})
    except WebSocketDisconnect:
        pass
    finally:
        del connected[player_id]
        del positions[player_id]
        await broadcast({"type": "leave", "id": player_id})