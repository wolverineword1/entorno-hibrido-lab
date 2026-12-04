import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    db_status = "Configurada" if os.environ.get("DATABASE_URL") else "Pendiente (usando modo prueba)"
    return jsonify({
        "estado": "Activo",
        "mensaje": "Servidor híbrido funcionando en Docker!",
        "base_de_datos": db_status
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
