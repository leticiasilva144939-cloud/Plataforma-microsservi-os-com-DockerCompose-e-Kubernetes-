from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)


def conectar_banco():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME", "pedidos"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres")
    )


def criar_tabela():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id SERIAL PRIMARY KEY,
            cliente VARCHAR(100) NOT NULL,
            produto VARCHAR(100) NOT NULL,
            status VARCHAR(50) NOT NULL
        )
    """)

    cursor.execute("""
        SELECT COUNT(*) FROM pedidos
    """)

    quantidade = cursor.fetchone()[0]

    if quantidade == 0:
        cursor.execute("""
            INSERT INTO pedidos (cliente, produto, status)
            VALUES
            ('Maria', 'Notebook', 'Processando'),
            ('João', 'Mouse', 'Enviado')
        """)

    conexao.commit()
    cursor.close()
    conexao.close()


@app.route("/")
def home():
    return jsonify({
        "servico": "Pedidos",
        "status": "online"
    })


@app.route("/pedidos")
def listar_pedidos():
    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT id, cliente, produto, status
        FROM pedidos
        ORDER BY id
    """)

    pedidos = cursor.fetchall()

    cursor.close()
    conexao.close()

    resultado = []

    for pedido in pedidos:
        resultado.append({
            "id": pedido[0],
            "cliente": pedido[1],
            "produto": pedido[2],
            "status": pedido[3]
        })

    return jsonify(resultado)


if __name__ == "__main__":
    criar_tabela()
    app.run(host="0.0.0.0", port=5001)