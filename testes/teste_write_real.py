import asyncio
import sys
import os
import requests
import json
import time
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from interface import write_real, read_real, get_modbus_client

# Parâmetros de teste (modifique conforme necessário)
IP = "127.0.0.1"  # Altere para o IP do seu CLP
PORT = 502         # Altere se necessário
TIMEOUT = 10.0
REG = 100          # Altere para o endereço desejado
VALOR = 12.34      # Altere para o valor float desejado
API_BASE_URL = "http://127.0.0.1:8010"  # URL da sua API
HTTP_REQUEST_TIMEOUT_MARGIN = 5

async def teste_write_real():
    client = await get_modbus_client(IP, PORT, TIMEOUT)
    if client is None:
        print(f"Falha ao conectar em {IP}:{PORT}")
        return
    print(f"Escrevendo valor {VALOR} no endereço {REG}...")
    resultado = await write_real(client, REG, VALOR)
    if resultado is not None:
        print(f"Erro na escrita: {resultado}")
        return
    print("Leitura para validação...")
    valor_lido = await read_real(client, REG)
    print(f"Valor lido do endereço {REG}: {valor_lido}")
    if abs(valor_lido - VALOR) < 1e-4:
        print("Teste OK: valor escrito e lido são compatíveis.")
    else:
        print("Falha: valor lido difere do valor escrito.")

def call_api_write_real(api_base_url, ip, port, timeout, reg, valor):
    """Chama o endpoint /writeCLP/reset_alarmes_automatico para escrever um valor REAL."""
    url = f"{api_base_url}/writeCLP/reset_alarmes_automatico"
    payload = {
        "conexao": {
            "ip": ip,
            "port": port,
            "timeout": timeout
        },
        "registers": {
            "REAL": {"teste_real": [reg, valor]}
        }
    }
    request_timeout = timeout + HTTP_REQUEST_TIMEOUT_MARGIN
    start_time = time.perf_counter()
    try:
        print(f"Enviando escrita REAL via API... (Timeout HTTP: {request_timeout}s) Payload: {json.dumps(payload)}")
        response = requests.post(url, json=payload, timeout=request_timeout)
        response.raise_for_status()
        response_data = response.json()
        elapsed_time = time.perf_counter() - start_time
        print(f"Resposta da API ({elapsed_time:.4f}s): {json.dumps(response_data)}")
        if response_data.get("status") == "success":
            print("Escrita REAL executada com sucesso pela API.")
            return True
        else:
            print(f"Erro na API ao escrever REAL: {response_data.get('message')}")
            return False
    except requests.exceptions.Timeout:
        elapsed_time = time.perf_counter() - start_time
        print(f"Timeout ({elapsed_time:.4f}s) na chamada HTTP para escrita REAL: {url}")
        return False
    except requests.exceptions.RequestException as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"Erro HTTP ({elapsed_time:.4f}s) ao escrever REAL: {e}")
        return False
    except Exception as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"Erro inesperado ({elapsed_time:.4f}s) ao escrever REAL: {e}")
        return False

if __name__ == "__main__":
    # Chamada de teste via API
    call_api_write_real(API_BASE_URL, IP, PORT, TIMEOUT, REG, VALOR)
