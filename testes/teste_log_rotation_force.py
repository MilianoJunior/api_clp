# -------------------------------------------------------------------
# FLUXO DO MÓDULO
# 1. Configura o logger (importando do interface ou replicando para garantir)
# 2. Gera carga de logs (6MB) para forçar a rotação (limite é 5MB)
# 3. Verifica se o arquivo de backup (.1) foi criado
# -------------------------------------------------------------------

import logging
import os
import sys

# Adiciona o diretório pai ao path para importar o interface se necessário,
# mas para não ter efeitos colaterais, vamos replicar a CONFIGURAÇÃO exata aqui.
# Isso garante que estamos testando a LÓGICA da configuração.

from logging.handlers import RotatingFileHandler

TEST_LOG_FILE = "app_teste_rotacao.log"

def run_rotation_test():
    print(f"=== INICIANDO TESTE DE ROTAÇÃO DE LOG ===")
    print(f"Arquivo alvo: {TEST_LOG_FILE}")
    print("Configurando handler com limite de 100KB para teste rápido...")
    
    # Limpa arquivos anteriores
    if os.path.exists(TEST_LOG_FILE):
        os.remove(TEST_LOG_FILE)
    if os.path.exists(TEST_LOG_FILE + ".1"):
        os.remove(TEST_LOG_FILE + ".1")

    # 1. Configuração IGUAL à do interface.py, mas com limite menor (100KB) para não demorar
    # Se quiser testar o 5MB real, basta mudar maxBytes para 5*1024*1024
    handler = RotatingFileHandler(
        TEST_LOG_FILE, 
        maxBytes=100 * 1024, # 100 KB para teste
        backupCount=3,
        encoding='utf-8'
    )
    handler.setFormatter(logging.Formatter('%(asctime)s [%(levelname)s] %(message)s'))
    
    logger = logging.getLogger("TesteRotacao")
    logger.setLevel(logging.INFO)
    logger.addHandler(handler)

    # 2. Gera Logs
    print("Gerando logs...")
    # Uma linha tem ~100 bytes. Precisamos de ~1100 linhas para estourar 100KB.
    line_payload = "X" * 100
    
    for i in range(1500):
        logger.info(f"Linha de teste de carga para rotação {i} - {line_payload}")
    
    # 3. Verificação
    print("\n=== VERIFICANDO ARQUIVOS ===")
    
    files = [f for f in os.listdir('.') if f.startswith(TEST_LOG_FILE)]
    files.sort()
    
    for f in files:
        size = os.path.getsize(f)
        print(f"Arquivo: {f} | Tamanho: {size/1024:.2f} KB")

    if f"{TEST_LOG_FILE}.1" in files:
        print("\n✅ SUCESSO: Arquivo de rotação (.1) foi criado!")
    else:
        print("\n❌ ERRO: Arquivo de rotação não foi encontrado.")
        
    # Limpeza opcional
    input_cleanup = input("\nDeseja limpar os arquivos de teste? (s/n): ")
    if input_cleanup.lower() == 's':
        for f in files:
            os.remove(f)
        print("Arquivos limpos.")

if __name__ == "__main__":
    run_rotation_test()
