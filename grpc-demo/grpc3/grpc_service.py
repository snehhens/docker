import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

# In-memory database
users = {}

class UserService(user_pb2_grpc.UserServiceServicer):

    def CreateUser(self, request, context):
        users[request.id] = {
            "name": request.name,
            "email": request.email
        }
        return user_pb2.UserResponse(message="User created")

    def GetUser(self, request, context):
        user = users.get(request.id)
        if not user:
            # Return empty user (id = 0 indicates not found)
            return user_pb2.User()
        return user_pb2.User(
            id=request.id,
            name=user["name"],
            email=user["email"]
        )

    def UpdateUser(self, request, context):
        if request.id not in users:
            return user_pb2.UserResponse(message="User not found")

        users[request.id] = {
            "name": request.name,
            "email": request.email
        }
        return user_pb2.UserResponse(message="User updated")

    def DeleteUser(self, request, context):
        users.pop(request.id, None)
        return user_pb2.UserResponse(message="User deleted")

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    user_pb2_grpc.add_UserServiceServicer_to_server(
        UserService(), server
    )
    server.add_insecure_port("[::]:50051")
    server.start()
    print("✅ gRPC CRUD service running on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
