from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import sys
import os

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("GEMINI_API_KEY", "AIzaSyCSjH3SWKWIOvg0wWPXOr3VRusymGUgJdw")

if not API_KEY =="AIzaSyCSjH3SWKWIOvg0wWPXOr3VRusymGUgJdw":
    print("ERRO FATAL: Variável GEMINI_API_KEY não definida. O servidor não pode iniciar.")
    sys.exit(1)
try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel(model_name='gemini-2.5-flash')
    print("Modelo Gemini 2.5 Flash configurado com sucesso.")
except Exception as e:
    print(f"Erro na configuração do Gemini: {e}")
    sys.exit(1)

@app.route('/ask_gemini', methods=['POST'])
def ask_gemini():
    data = request.get_json()
    user_prompt = data.get('prompt')

    if not user_prompt:
        return jsonify({"Error": "Nenhuma pergunta foi fornecida no corpo da requisição"}), 400
    
    print(f"-> Recebido prompt do FrontEnd: {user_prompt}")

    try:
        response = model.generate_content(user_prompt)
        return jsonify({
            "response":response.text
        })
    except Exception as e:
        print(f"Erro na geração de conteúdo: {e}")
        return jsonify({"Error": "Erro ao seu comunicar com o modelo Gemini"}), 500
    
if __name__ == '__main__':
    app.run(debug=True, port=5000)