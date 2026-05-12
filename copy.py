import requests
import json
import os

# Configurações de Acesso
API_KEY = "AIzaSyArjKvCilyxqg3a6O73mQJMd_QaczShshY"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def gerar_conteudo_estrategico(foco):
    print(f"\n[SISTEMA] Gerando copy de alta conversão para: {foco}...")
    
    # Prompt focado em Estratégia Digital
    prompt = (
        f"Aja como um estrategista digital. Crie uma bio para um perfil profissional "
        f"focado em {foco}. A bio deve ter no máximo 80 caracteres e ser impactante. "
        f"Responda APENAS com a frase da bio."
    )
    
    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }
    
    try:
        response = requests.post(URL, json=payload)
        res_json = response.json()
        
        # Validação da resposta da IA
        if 'candidates' in res_json:
            bio_gerada = res_json['candidates'][0]['content']['parts'][0]['text'].strip()
        else:
            bio_gerada = "Estrategista Digital | Automação & IA"
            print("[AVISO] Usando bio padrão (verifique sua cota de API).")

        # Organizando os dados para o site
        dados = {
            "nome": "Vinicius Silva",
            "bio": bio_gerada,
            "foco_atual": foco
        }
        
        # Salvando o arquivo que o HTML vai ler
        with open("content.json", "w", encoding='utf-8') as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
            
        print(f"\n[SUCESSO] Conteúdo atualizado!")
        print(f"BIO GERADA: {bio_gerada}")
        
    except Exception as e:
        print(f"\n[ERRO] Falha na conexão: {e}")

if __name__ == "__main__":
    os.system('clear')
    print("--- BIO-LINK-PRO | NÚCLEO DE COPY ---")
    foco = input("Qual o nicho/foco do seu perfil hoje? ")
    gerar_conteudo_estrategico(foco)
