import os
from flask import Flask, request, jsonify
from format_cpf import clean_cpf, mask_cpf, extract_cpfs

app = Flask(__name__)

@app.get("/")
def home():
    return "API de CPF ativa. Use POST /format ou /extract."

@app.post("/format")
def format_cpf_route():
    data = request.get_json(silent=True) or {}
    cpf = data.get("cpf", "")
    return jsonify({
        "original": cpf,
        "limpo": clean_cpf(cpf),
        "formatado": mask_cpf(cpf)
    })

@app.post("/extract")
def extract_cpfs_route():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    return jsonify({
        "original": text,
        "cpfs": extract_cpfs(text)
    })

if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
