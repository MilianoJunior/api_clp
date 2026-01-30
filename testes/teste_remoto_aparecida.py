# -------------------------------------------------------------------
# FLUXO DO MÓDULO
# 1. main → executa o teste de leitura na API do cliente (CGH APARECIDA)
# -------------------------------------------------------------------

import urllib.request
import urllib.error
import json
import time

# -------------------------------------------------------------------
# CONFIGURAÇÕES
# -------------------------------------------------------------------
# IP e Porta da API que está rodando na usina (acesso via Tailscale)
API_HOST = "100.110.212.125"  # 1-pc-cgh-aparecida-externo
API_PORT = 8010

# Endpoint de LEITURA da API.
# IMPORTANTE: Se o serviço na usina estiver antigo, ele pode não ter a rota /diagnostics ainda,
# mas certamente deve ter a rota de leitura padrão se já estava rodando.
URL_LEITURA = f"http://{API_HOST}:{API_PORT}/readCLP/leituras"

# Configuração Exata do Payload solicitada
PAYLOAD = {
    # Conexão que a API da usina fará localmente com o CLP dela
    "conexao": {
        "ip": "192.168.10.2",
        "port": 502,
        "timeout": 5.0
    },
    # Registros a ler
    "registers": {
        "Potência Ativa": [13407, "INT", {"offset": -1}],
        "Nivel montante": [13519, "REAL", {"offset": -1, "converter": "word_order"}],
        "Nivel jusante UG-01": [13521, "REAL", {"offset": -1, "converter": "word_order"}],
        "UP (parada)": [20326, "BOOLEAN", {"offset": -1}],
        "US (sincronizado)": [20330, "BOOLEAN", {"offset": -1}]
    }
}

# -------------------------------------------------------------------
# EXECUÇÃO
# -------------------------------------------------------------------
def main():
    print(f"=== TESTE DE VALIDAÇÃO: CGH APARECIDA ===")
    print(f"Alvo: {URL_LEITURA}")
    print("Enviando requisição de leitura...")

    try:
        data_json = json.dumps(PAYLOAD).encode("utf-8")
        req = urllib.request.Request(
            URL_LEITURA, 
            data=data_json, 
            headers={'Content-Type': 'application/json'},
            method="POST"
        )
        
        start = time.time()
        with urllib.request.urlopen(req, timeout=10) as response:
            body = response.read().decode('utf-8')
            status = response.getcode()
            
        duration = time.time() - start
        
        print(f"\n[OK] Resposta recebida em {duration:.2f}s (Status {status})")
        
        # Parse e formatação
        resposta = json.loads(body)
        print("\n--- DADOS LIDOS DO CLP ---")
        
        if resposta.get("status") == "success":
            dados = resposta.get("data", {})
            for key, value in dados.items():
                # Formatação simples para melhor leitura
                val_str = f"{value:.2f}" if isinstance(value, float) else str(value)
                print(f"{key:.<40} {val_str}")
        else:
            print(f"ERRO NA RESPOSTA DA API: {resposta.get('message')}")
            print(json.dumps(resposta, indent=2))

    except urllib.error.URLError as e:
        print(f"\n[FALHA] Não foi possível conectar na API em {API_HOST}:{API_PORT}")
        print(f"Erro: {e}")
        print("Dicas:")
        print("1. Verifique se o serviço 'CLPReader' está rodando no PC da usina.")
        print("2. Verifique se o Firewall do Windows na usina permite porta 8010.")
        print("3. Tente pingar o IP 100.110.212.125.")
        
    except Exception as e:
        print(f"\n[ERRO] Ocorreu uma exceção inesperada: {e}")

if __name__ == "__main__":
    main()
