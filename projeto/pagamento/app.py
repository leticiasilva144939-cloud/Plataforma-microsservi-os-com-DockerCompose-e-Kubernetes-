from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "servico": "Pagamento",
        "status": "online"
    })

@app.route("/pagamento")
def pagamento():
    return jsonify({
        "status": "Pagamento aprovado"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)