# -------------------------------------------------------------------
# FLUXO DO MÓDULO
# 1. trigger_clp_error → tenta ler de um CLP inexistente para gerar log de erro
# 2. check_diagnostics → consulta /diagnostics e verifica se o erro apareceu
# 3. main → orquestra o teste
# -------------------------------------------------------------------

import urllib.request
import urllib.error
import json
import time

# -------------------------------------------------------------------
# CONFIGURAÇÕES
# -------------------------------------------------------------------
BASE_URL = "http://127.0.0.1:8010"
READ_URL = f"{BASE_URL}/readCLP/leituras"
DIAG_URL = f"{BASE_URL}/diagnostics"

# -------------------------------------------------------------------
# FUNÇÕES
# -------------------------------------------------------------------
def trigger_clp_error():
    print(f"\n[1] Tentando ler de CLP inexistente para gerar log...")
    
    # Payload configurado para falhar (porta 9999 local fechada)
    payload = {
        "conexao": {
            "ip": "127.0.0.1",
            "port": 9999,
            "timeout": 2.0
        },
        "registers": {
            "teste_erro": [100, "INT", {"offset": 0}]
        }
    }
    
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(READ_URL, data=data, headers={'Content-Type': 'application/json'})
    
    try:
        with urllib.request.urlopen(req) as response:
            print("Resposta inesperada (sucesso):", response.read().decode())
    except urllib.error.HTTPError as e:
        # A API retorna 200 mesmo com erro de negócio (status: error), mas se retornar 500 pegamos aqui
        print(f"HTTP Error: {e.code} - {e.read().decode()}")
    except Exception as e:
        # Como a API trata exceções e retorna JSON com "status": "error", 
        # o urllib deve considerar 200 OK. Vamos ver o conteúdo.
        print(f"Erro na requisição (pode ser normal se a API cair): {e}")

    # Se a API segue o padrão do arquivo interface.py, ela retorna 200 OK com json body indicando erro.
    # Vamos adaptar para garantir que enviamos a requisição.
    # O urllib.urlopen lança erro apenas para status >= 400.
    # Se a API retorna 200 com message de erro, o código acima finaliza sem exceção HTTP, o que é bom.

def check_diagnostics():
    print(f"\n[2] Consultando {DIAG_URL} para verificar logs...")
    
    # Aguarda um breve momento para garantir que o log foi escrito (basta ms se for assíncrono/buffer)
    time.sleep(1) 
    
    try:
        url = f"{DIAG_URL}?log_lines=10"
        with urllib.request.urlopen(url) as response:
            body = response.read().decode('utf-8')
            data = json.loads(body)
            
            print("\n=== RESPOSTA DA API (Resumo) ===")
            print(f"Status: {data.get('status')}")
            
            logs = data.get("data", {}).get("logs", [])
            print(f"\n=== LOGS CAPTURADOS ({len(logs)}) ===")
            
            encontrou_erro = False
            for line in logs:
                print(f"LOG: {line}")
                if "127.0.0.1:9999" in line or "ConnectionRefusedError" in line or "sem conexão" in line:
                    encontrou_erro = True
            
            print("\n=== RESULTADO ===")
            if encontrou_erro:
                print("✅ SUCESSO: O log de erro do CLP foi encontrado na rota de diagnóstico.")
            else:
                print("❌ FALHA: O log de erro não foi encontrado ou é diferente do esperado.")

    except Exception as e:
        print(f"ERRO ao consultar diagnósticos: {e}")

# -------------------------------------------------------------------
# EXECUÇÃO
# -------------------------------------------------------------------
def main():
    # 1. Gera o erro
    trigger_clp_error()
    
    # 2. Verifica se apareceu no diagnostics
    check_diagnostics()

if __name__ == "__main__":
    main()
