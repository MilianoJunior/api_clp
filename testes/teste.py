"""Script para testar leituras repetidas na rota da API Modbus."""

import argparse
import json
import os
import random
import time
from typing import Any

import requests


def pretty_print(prefix: str, payload: Any) -> None:
    print(prefix)
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def montar_payload() -> dict[str, Any]:
    conexao = {
        "ip": os.environ.get("MODBUS_IP", "10.200.20.41"),
        # "ip": "127.0.0.1",
        "port": int(os.environ.get("MODBUS_PORT", "502")),
        "timeout": float(os.environ.get("MODBUS_TIMEOUT", "5")),
    }

    endereco = 19169
    registers = {
        "nivel_montante": [19101, "REAL", {"offset": -1, "converter": "word_order"}],
        "nivel_jusante_ug01": [19103, "REAL", {"offset": -1, "converter": "word_order"}],
        "enrolamento_fase_a_value": [13469, "REAL", {"offset": -1, "converter": "word_order"}],
        "enrolamento_fase_a_alarmes": [13989, "REAL", {"offset": -1, "converter": "word_order"}],
        # Diagnóstico para novo CLP: testar combinações de conversão
        "vibracao_word_swap": [19167, "REAL", {"offset": -1, "converter": "word_order"}],
        "vibracao_endianness": [19167, "REAL", {"offset": -1, "converter": "endianness"}],
        "vibracao_byte_order": [19167, "REAL", {"offset": -1, "converter": "byte_order"}],
        "vibracao_swap": [19167, "REAL", {"offset": -1, "converter": "swap"}],
        "vibracao_word_swap_offset0": [19167, "REAL", {"offset": 0, "converter": "word_order"}],
        "vibracao_endianness_offset0": [19167, "REAL", {"offset": 0, "converter": "endianness"}],
        "vibracao_byte_order_offset0": [19167, "REAL", {"offset": 0, "converter": "byte_order"}],
        "vibracao_swap_offset0": [19167, "REAL", {"offset": 0, "converter": "swap"}],
        "vibracao_word_swap_offset_plus1": [19167, "REAL", {"offset": 1, "converter": "word_order"}],
        "vibracao_endianness_offset_plus1": [19167, "REAL", {"offset": 1, "converter": "endianness"}],
        "vibracao_byte_order_offset_plus1": [19167, "REAL", {"offset": 1, "converter": "byte_order"}],
        "vibracao_swap_offset_plus1": [19167, "REAL", {"offset": 1, "converter": "swap"}],
        # Words crus para inspeção
        "vibracao_word_low": [19167, "INT", {"offset": -1}],
        "vibracao_word_high": [19168, "INT", {"offset": -1}],
        "vibracao_word_low_offset0": [19167, "INT", {"offset": 0}],
        "vibracao_word_high_offset0": [19168, "INT", {"offset": 0}],
        "vibracao_word_low_offset_plus1": [19167, "INT", {"offset": 1}],
        "vibracao_word_high_offset_plus1": [19168, "INT", {"offset": 1}],
    }

    return {"conexao": conexao, "registers": registers}


def executar_leitura(api_url: str, payload: dict[str, Any], idx: int, total: int) -> None:
    inicio = time.time()
    print(f"\n=== Leitura {idx}/{total} ===")
    pretty_print("Payload enviado:", payload)

    try:
        response = requests.post(f"{api_url}/readCLP/leituras", json=payload, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        print(f"Falha na requisição: {exc}")
        return

    pretty_print("Resposta da API:", response.json())
    print(f"Tempo de execução: {time.time() - inicio:.3f} segundos")


def main() -> None:
    parser = argparse.ArgumentParser(description="Executa múltiplas leituras contra a API.")
    parser.add_argument(
        "-n",
        "--leituras",
        type=int,
        default=int(os.environ.get("NUM_LEITURAS", "1")),
        help="Quantidade de leituras consecutivas a realizar.",
    )
    parser.add_argument(
        "-d",
        "--delay-max",
        type=float,
        default=float(os.environ.get("MAX_DELAY", "2")),
        help="Intervalo máximo (segundos) de espera aleatória entre leituras.",
    )
    args = parser.parse_args()

    api_url = os.environ.get("API_BASE_URL", "http://100.93.197.110:8010")
    # api_url = "http://127.0.0.1:8010"
    payload = montar_payload()

    total = max(1, args.leituras)
    for i in range(1, total + 1):
        executar_leitura(api_url, payload, i, total)

        if i < total and args.delay_max > 0:
            intervalo = random.uniform(0, args.delay_max)
            print(f"Aguardando {intervalo:.2f}s antes da próxima leitura...")
            time.sleep(intervalo)


if __name__ == "__main__":
    print("Hora de início: ", time.strftime("%H:%M:%S"))
    main()
    print("Hora de término: ", time.strftime("%H:%M:%S"))
