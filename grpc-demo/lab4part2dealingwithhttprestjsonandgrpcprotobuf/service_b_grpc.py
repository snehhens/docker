import grpc
from concurrent import futures
import calculator_pb2
import calculator_pb2_grpc

class CalculatorService(calculator_pb2_grpc.CalculatorServicer):
    def Add(self, request, context):
        print("gRPC Service B received request")
        return calculator_pb2.AddReply(
            result=request.a + request.b
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    calculator_pb2_grpc.add_CalculatorServicer_to_server(
        CalculatorService(), server
    )
    server.add_insecure_port("[::]:50051")
    server.start()
    print("Microservice B (gRPC) running on port 50051")
    server.wait_for_termination()

if __name__ == "__main__":
    serve()
