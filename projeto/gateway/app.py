from flask import Flask, jsonify
import requests
import os

app = Flask(__name__)

PEDIDOS_URL = os.getenv("PEDIDOS_URL", "http://pedidos:5001")

@app.route("/")
def home():
    return jsonify({
        "servico": "API Gateway",
        "status": "online"
    })

@app.route("/pedidos")
def pedidos():
    try:
        response = requests.get(f"{PEDIDOS_URL}/pedidos")
        return response.json()
    except Exception:
        return jsonify({"erro": "Serviço de pedidos indisponível"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)