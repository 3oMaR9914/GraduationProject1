import socket
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

import models
from database import engine 
from routers import user, task, auth


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(task.router)
app.include_router(auth.router)

if __name__ == "__main__":
    host = "0.0.0.0"
    port = 8000

    # Get container/server public IP (if exposed)
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    print(f"🚀 Server is running locally at: http://127.0.0.1:{port}")
    print(f"🌍 Server is listening on: http://{local_ip}:{port}")
    print("⚠️  Reminder: If hosting provider blocks ports, this won't be accessible from outside.")

    uvicorn.run("main:app", host=host, port=port, reload=True)