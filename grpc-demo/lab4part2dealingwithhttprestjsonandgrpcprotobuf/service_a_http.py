from flask import Flask, request, jsonify
import grpc
import calculator_pb2
import calculator_pb2_grpc

app = Flask(__name__)

# gRPC client connection to Microservice B
channel = grpc.insecure_channel("localhost:50051")
stub = calculator_pb2_grpc.CalculatorStub(channel)

@app.route("/add", methods=["POST"])
def add_numbers():
    data = request.get_json()
    a = data["a"]
    b = data["b"]

    print("Microservice A received HTTP request")

    # Call gRPC service
    grpc_response = stub.Add(
        calculator_pb2.AddRequest(a=a, b=b)
    )

    return jsonify({
        "result": grpc_response.result,
        "message": "Result from gRPC Microservice"
    })

if __name__ == "__main__":
    print("Microservice A (HTTP REST) running on port 5000")
    app.run(port=5000)
