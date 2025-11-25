import google.generativeai as genai
import sys

try:
    api_key = "AIzaSyCSjH3SWKWIOvg0wWPXOr3VRusymGUgJdw"
    genai.configure(api_key=api_key)
except Exception as e:
    print(f"Erro ao configurar o SDK do Gemini: {e}")
    sys.exit(1)

# Inicializando o MODELO

print("Inicializando o modelo...")
try:
    model = genai.GenerativeModel(model_name='gemini-2.5-flash')
except Exception as e:
    print(f"Erro ao iniciar o modelo: {e}")
    sys.exit(1)

# Gerar Conteúdo
print("Gerando conteúdo...")
response = model.generate_content(input("Qual sua pergunta?"))

# Exibir as respostas
print("\n --- Reposta do GEMINI ---")
print(response.text) 
print("----------------------------")