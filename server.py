from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

from src.validators import ErroEntradaInvalida, validar_sequencia

app = Flask(__name__, static_folder=str(FRONTEND_DIR), static_url_path="")


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "app": "Sincronizador de Padrões"})

 
@app.route("/api/processar", methods=["POST"])
def processar():
    dados = request.get_json(silent=True)
 
    if not dados:
        return jsonify({"erro": "O corpo da requisicao precisa ser JSON."}), 400
 
    helena = (dados.get("helena") or "").strip()
    marcus  = (dados.get("marcus")  or "").strip()
    metodo  = (dados.get("metodo")  or "dp").strip()
 
    # Validacao oficial no backend (independente do que o frontend ja fez)
    try:
        validar_sequencia(helena, "Helena", 1)
        validar_sequencia(marcus,  "Marcus",  1)
    except ErroEntradaInvalida as erro:
        return jsonify({"erro": str(erro)}), 400
 
    # Aqui os dados estao validados e prontos para ir ao C#
    # (a integracao com csharp_adapter sera adicionada nas proximas etapas)
    return jsonify({
        "resultado": "Dados validados. Processamento sera adicionado nas proximas etapas.",
        "helena": helena,
        "marcus": marcus,
        "metodo": metodo,
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

