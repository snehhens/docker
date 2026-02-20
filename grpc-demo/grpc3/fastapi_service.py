from fastapi import FastAPI
from pydantic import BaseModel
import grpc
import user_pb2
import user_pb2_grpc

app = FastAPI()

# gRPC client
channel = grpc.insecure_channel("localhost:50051")
stub = user_pb2_grpc.UserServiceStub(channel)

class User(BaseModel):
    id: int
    name: str
    email: str

@app.post("/users")
def create_user(user: User):
    response = stub.CreateUser(
        user_pb2.User(
            id=user.id,
            name=user.name,
            email=user.email
        )
    )
    return {"message": response.message}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    response = stub.GetUser(user_pb2.UserId(id=user_id))

    if response.id == 0:
        return {"error": "User not found"}

    # ✅ FIX: convert gRPC object to JSON
    return {
        "id": response.id,
        "name": response.name,
        "email": response.email
    }

@app.put("/users")
def update_user(user: User):
    response = stub.UpdateUser(
        user_pb2.User(
            id=user.id,
            name=user.name,
            email=user.email
        )
    )
    return {"message": response.message}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    response = stub.DeleteUser(
        user_pb2.UserId(id=user_id)
    )
    return {"message": response.message}
