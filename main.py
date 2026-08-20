import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

# Conecta ao Gemini usando a sua chave que estará escondida no Render
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/perguntar", methods=["POST"])
def responder_usuario():
    try:
        dados = request.get_json()
        pergunta = dados.get("pergunta")
        
        if not pergunta:
            return jsonify({"erro": "Nenhuma pergunta foi enviada"}), 400
            
        # Usa o modelo Gemini 2.5 Flash (rápido e extremamente barato)
        resposta_gemini = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=pergunta,
        )
        
        return jsonify({"resposta": resposta_gemini.text})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
