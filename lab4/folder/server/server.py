from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/square", methods=["POST"])
def square():
    data = request.get_json()
    num = data["number"]
    return jsonify({"result": num * num})

app.run(host="0.0.0.0", port=5000)
