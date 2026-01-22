import requests
import json

# Configuração
MODELO = "llama3.1"
URL = "http://localhost:11434/api/generate"

def traduzir_objeto_tecnico(dados_originais):
    prompt = (
        f"Você é um tradutor técnico. Receba este JSON e traduza apenas os valores das chaves para Português, "
        "mantendo o contexto de engenharia de software. Não altere as chaves. "
        f"JSON: {json.dumps(dados_originais)}"
    )

    payload = {
        "model": MODELO,
        "prompt": prompt,
        "stream": False,
        "format": "json"
    }

    response = requests.post(URL, json=payload)
    return json.loads(response.json()['response'])

# Exemplo de uso: simulando um arquivo de tradução de sistema
interface_ingles = {
    "login_button": "Submit credentials",
    "error_message": "Timeout while connecting to the database",
    "header_title": "Deployment Dashboard"
}

resultado = traduzir_objeto_tecnico(interface_ingles)
print(json.dumps(resultado, indent=4, ensure_ascii=False))