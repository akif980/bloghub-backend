# realtime/manager.py
from typing import List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()




# from typing import List
# from fastapi import WebSocket
# from sqlalchemy.orm import Session
# from models.notifications import Notification
# from db.database import get_db
# 
# class ConnectionManager:
#     def __init__(self):
#         self.active_connections: List[WebSocket] = []
# 
#     async def connect(self, websocket: WebSocket):
#         await websocket.accept()
#         self.active_connections.append(websocket)
# 
#     def disconnect(self, websocket: WebSocket):
#         self.active_connections.remove(websocket)
# 
#     async def broadcast(self, message: str, db: Session):
#         # 1️⃣ Save in DB
#         users = db.query(User).all()  # or filter specific users
#         for u in users:
#             notif = Notification(user_id=u.id, message=message)
#             db.add(notif)
#         db.commit()
# 
#         # 2️⃣ Send to all connected clients
#         for connection in self.active_connections:
#             await connection.send_text(message)
# 
# manager = ConnectionManager()