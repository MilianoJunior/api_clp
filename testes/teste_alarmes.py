import requests
import time
import json
'''
AlarmRecord[419](input:= Temperaturas01.Trip, reset:= reset, output=> Alarm_Matriz[28].00 );											(*[28.00] - PCP-U1 - Gerador - Temperatura  Fase A  - Alta - Trip *)
	AlarmRecord[420](input:= Temperaturas01.Alarme, reset:= reset, output=> Alarm_Matriz[28].01 );										(*[28.01] - PCP-U1 - Gerador - Temperatura  Fase A  - Alta - Alarme *)
	AlarmRecord[421](input:= Temperaturas01.Sensor_Aberto, reset:= reset, output=> Alarm_Matriz[28].02 );								(*[28.02] - PCP-U1 - Gerador - Temperatura  Fase A - Sensor Aberto *)
	AlarmRecord[422](input:= Temperaturas01.Sensor_EmCurto, reset:= reset, output=> Alarm_Matriz[28].03 );							(*[28.03] - PCP-U1 - Gerador - Temperatura  Fase A - Sensor em Curto-Circuito *)

	AlarmRecord[423](input:= Temperaturas02.Trip, reset:= reset, output=> Alarm_Matriz[28].04 );											(*[28.04] - PCP-U1 - Gerador - Temperatura  Fase B - Alta - Trip *)
	AlarmRecord[424](input:= Temperaturas02.Alarme, reset:= reset, output=> Alarm_Matriz[28].05 );										(*[28.05] - PCP-U1 - Gerador - Temperatura  Fase B - Alta - Alarme *)
	AlarmRecord[425](input:= Temperaturas02.Sensor_Aberto, reset:= reset, output=> Alarm_Matriz[28].06 );								(*[28.06] - PCP-U1 - Gerador - Temperatura  Fase B - Sensor Aberto *)
	AlarmRecord[426](input:= Temperaturas02.Sensor_EmCurto, reset:= reset, output=> Alarm_Matriz[28].07 );							(*[28.07] - PCP-U1 - Gerador - Temperatura  Fase B - Sensor em Curto-Circuito *)

    (* 0x24707*)	Alarme_419					AT%MX776.2: BOOL;
	(* 0x24708*)	Alarme_420					AT%MX776.3: BOOL;
	(* 0x24709*)	Alarme_421					AT%MX776.4: BOOL;
	(* 0x24710*)	Alarme_422					AT%MX776.5: BOOL;
	(* 0x24711*)	Alarme_423					AT%MX776.6: BOOL;
	(* 0x24712*)	Alarme_424					AT%MX776.7: BOOL;
	(* 0x24713*)	Alarme_425					AT%MX776.8: BOOL;
	(* 0x24714*)	Alarme_426					AT%MX776.9: BOOL;

'''
# --- Configuração ---
# O dicionário 'usinas' que você forneceu
# 24779 [31.10]: UG01 - Reserva - 491
# 24781 [31.12]: UG01 - Reserva - 493
# 24665 [24.07]: UG02 - Reserva - 377

# [24.07]: UG02 - Reserva

usinas = {
    "CGH APARECIDA": {
        "IP_VPN": "100.110.212.125",  # IP_VPN agora especifica o host da API para esta usina
        # "IP_VPN": "localhost",
        "PORT_VPN": 8010,       # PORT_VPN agora especifica a porta da API para esta usina
        "TIMEOUT_VPN": 10.0,    # Pode ser usado como timeout para chamadas à API, se desejado
        "UNIDADES": {
            "UG-02": {
                "IP_CLP": "192.168.10.2",
                "PORT_CLP": 502,
                "TIMEOUT_CLP": 10.0,
                "LEITURAS": {
                    "REAL": {
                        "UHLM Pressão Óleo": 13289,
                        "Turbina posição do distribuidor": 13317
                    },
                    "INT": {
                        "Turbina Velocidade": 13321,
                        "Turbina Vazão": 13323
                    },
                },
                "ALARMES": {
                    "BOOLEAN": {
                        "[16.03]: PCP/PSA - - RegV - Falha de Regulador de Velocidade EngeAVS - Trip": 24532,
                        "[16.13]: PCP/PSA - - RegV - Falha de Sensor de Posição Rotor Turbina - Trip":24542,
                    },
                },
                "RESET_ALARMES_AUTOMATICO": {
                    "BOOLEAN": {
                        "CalaSirene SuperSEP": [12852, True],
                        "Reset SuperSEP": [12849, True],
                        "Reset Local": [12850, True],
                        
                    }
                }
            },
        }
    },
    "CGH FAE": {
        "IP_VPN": "100.106.33.66",
        "PORT_VPN": 8010,
        "TIMEOUT_VPN": 10.0,
        "UNIDADES": {
            # "UG-01": {
            #     "IP_CLP": "192.168.1.2",
            #     "PORT_CLP": 502,
            #     "TIMEOUT_CLP": 10.0,
            #     "LEITURAS": {
            #         "REAL": {
            #             "UHLM Pressão Óleo": 13289,
            #             "Turbina posição do distribuidor": 13317
            #         },
            #         "INT": {
            #             "Turbina Velocidade": 13321,
            #             "Turbina Vazão": 13323
            #         },
            #     },
            #     "ALARMES": {
            #         "BOOLEAN": {
            #             # "[01.00] - PCP-U1 - Botão de Emergência Acionado": 24289,
            #             # "[01.01] - PCP-U1 - Botão de Emergência Acionado - SuperSEP": 24290
            #         },
            #     },
            #     "RESET_ALARMES_AUTOMATICO": {
            #         "BOOLEAN": {
            #             "Reset SuperSEP": [12529, True],
            #             "CalaSirene SuperSEP": [12531, True]
            #         }
            #     }
            # },
            "UG-02": {
                "IP_CLP": "192.168.10.3", # CLP inacessível para teste de falha
                "PORT_CLP": 502,
                "TIMEOUT_CLP": 5.0, # Reduzido para falhar mais rápido no teste
                "LEITURAS": {
                    "REAL": {
                        "UHLM Pressão Óleo": 13289,
                        "Turbina posição do distribuidor": 13317
                    },
                    "INT": {
                        "Turbina Velocidade": 13321,
                        "Turbina Vazão": 13323
                    },
                },
                "ALARMES": {
                    "BOOLEAN": {
                        "[19.10]: UG02 - RegV - Falha de Sensor de Posição Distribuidor Turbina - Alarme": 24587,
                    },
                },
                "RESET_ALARMES_AUTOMATICO": {
                    "BOOLEAN": {
                        "Reset SuperSEP": [12529, True],
                        "CalaSirene SuperSEP": [12532, True]
                    }
                }
            },
        }
    }
}

POLLING_INTERVAL_SECONDS = 3
# Timeout para a requisição HTTP à API. Pode ser o TIMEOUT_VPN da usina
# ou um valor fixo. Usaremos o TIMEOUT_CLP da unidade + uma margem.
HTTP_REQUEST_TIMEOUT_MARGIN = 5 
# --- Fim da Configuração ---

def get_api_base_url(usina_config):
    """Constrói a URL base da API a partir da configuração da usina."""
    ip_vpn = usina_config.get("IP_VPN")
    port_vpn = usina_config.get("PORT_VPN")
    if not ip_vpn or not port_vpn:
        raise ValueError("IP_VPN ou PORT_VPN não definidos na configuração da usina.")
    return f"http://{ip_vpn}:{port_vpn}"

def call_api_read_alarms(api_base_url, usina_nome, unidade_nome, conexao_clp_config, alarmes_config):
    """Chama o endpoint /readCLP/alarmes da API."""
    url = f"{api_base_url}/readCLP/alarmes"
    payload = {
        "conexao": {
            "ip": conexao_clp_config["IP_CLP"],
            "port": conexao_clp_config["PORT_CLP"],
            "timeout": conexao_clp_config["TIMEOUT_CLP"]
        },
        "registers": alarmes_config
    }
    
    request_timeout = conexao_clp_config["TIMEOUT_CLP"] + HTTP_REQUEST_TIMEOUT_MARGIN
    start_time = time.perf_counter()
    try:
        print(f"[{usina_nome} - {unidade_nome}] Lendo alarmes... (Timeout HTTP: {request_timeout}s) Payload: {json.dumps(payload)}")
        response = requests.post(url, json=payload, timeout=request_timeout)
        response.raise_for_status()
        
        response_data = response.json()
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Resposta leitura ({elapsed_time:.4f}s): {json.dumps(response_data)}")

        if response_data.get("status") == "success" and response_data.get("data"):
            return response_data["data"].get("BOOLEAN", {})
        else:
            print(f"[{usina_nome} - {unidade_nome}] Erro na API ao ler alarmes: {response_data.get('message')}")
            return None
    except requests.exceptions.Timeout:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Timeout ({elapsed_time:.4f}s) na chamada HTTP para ler alarmes: {url}")
        return None
    except requests.exceptions.RequestException as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Erro HTTP ({elapsed_time:.4f}s) ao ler alarmes: {e}")
        return None
    except Exception as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Erro inesperado ({elapsed_time:.4f}s) ao ler alarmes: {e}")
        return None

def call_api_reset_alarms(api_base_url, usina_nome, unidade_nome, conexao_clp_config, reset_config):
    """Chama o endpoint /writeCLP/reset_alarmes_automatico da API."""
    url = f"{api_base_url}/writeCLP/reset_alarmes_automatico"
    payload = {
        "conexao": {
            "ip": conexao_clp_config["IP_CLP"],
            "port": conexao_clp_config["PORT_CLP"],
            "timeout": conexao_clp_config["TIMEOUT_CLP"]
        },
        "registers": reset_config
    }

    request_timeout = conexao_clp_config["TIMEOUT_CLP"] + HTTP_REQUEST_TIMEOUT_MARGIN
    start_time = time.perf_counter()
    try:
        print(f"[{usina_nome} - {unidade_nome}] Executando reset... (Timeout HTTP: {request_timeout}s) Payload: {json.dumps(payload)}")
        response = requests.post(url, json=payload, timeout=request_timeout)
        response.raise_for_status()
        
        response_data = response.json()
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Resposta reset ({elapsed_time:.4f}s): {json.dumps(response_data)}")

        if response_data.get("status") == "success":
            print(f"[{usina_nome} - {unidade_nome}] Reset executado com sucesso pela API.")
            return True
        else:
            print(f"[{usina_nome} - {unidade_nome}] Erro na API ao resetar: {response_data.get('message')}")
            return False
    except requests.exceptions.Timeout:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Timeout ({elapsed_time:.4f}s) na chamada HTTP para resetar: {url}")
        return False
    except requests.exceptions.RequestException as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Erro HTTP ({elapsed_time:.4f}s) ao resetar: {e}")
        return False
    except Exception as e:
        elapsed_time = time.perf_counter() - start_time
        print(f"[{usina_nome} - {unidade_nome}] Erro inesperado ({elapsed_time:.4f}s) ao resetar: {e}")
        return False

def main_loop():
    """Loop principal que monitora e aciona resets."""
    print("Iniciando monitoramento de alarmes e lógica de reset...")
    overall_start_time = time.perf_counter()
    cycle_count = 0

    while True:
        cycle_start_time = time.perf_counter()
        cycle_count += 1
        print(f"\n===== INÍCIO DO CICLO {cycle_count} (Tempo total: {time.perf_counter() - overall_start_time:.2f}s) =====")

        for usina_nome, usina_config in usinas.items():
            try:
                api_base_url = get_api_base_url(usina_config)
            except ValueError as e:
                print(f"Erro ao obter URL da API para {usina_nome}: {e}. Pulando usina.")
                continue

            for unidade_nome, unidade_config in usina_config.get("UNIDADES", {}).items():
                print(f"\n--- Processando {usina_nome} / {unidade_nome} (API: {api_base_url}) ---")
                
                alarmes_config_para_api = unidade_config.get("ALARMES")
                if not alarmes_config_para_api or not alarmes_config_para_api.get("BOOLEAN"):
                    print(f"[{usina_nome} - {unidade_nome}] Configuração ALARMES.BOOLEAN não encontrada. Pulando.")
                    continue

                conexao_clp_config = {
                    "IP_CLP": unidade_config.get("IP_CLP"),
                    "PORT_CLP": unidade_config.get("PORT_CLP"),
                    "TIMEOUT_CLP": unidade_config.get("TIMEOUT_CLP")
                }
                if not all(conexao_clp_config.values()): # Verifica se IP, Porta, Timeout do CLP estão definidos
                    print(f"[{usina_nome} - {unidade_nome}] Configuração de conexão CLP (IP_CLP, PORT_CLP, TIMEOUT_CLP) incompleta. Pulando.")
                    continue

                status_alarmes_booleanos = call_api_read_alarms(
                    api_base_url,
                    usina_nome,
                    unidade_nome,
                    conexao_clp_config,
                    alarmes_config_para_api
                )

                if status_alarmes_booleanos is None:
                    print(f"[{usina_nome} - {unidade_nome}] Falha ao ler alarmes.")
                    continue # Continua para a próxima unidade/usina

                alarme_ativo_encontrado = False
                for nome_alarme, estado_alarme in status_alarmes_booleanos.items():
                    if estado_alarme is True:
                        print(f"[{usina_nome} - {unidade_nome}] ALARME ATIVO: {nome_alarme}")
                        alarme_ativo_encontrado = True
                        break
                
                if alarme_ativo_encontrado:
                    reset_config_para_api = unidade_config.get("RESET_ALARMES_AUTOMATICO")
                    if not reset_config_para_api or not reset_config_para_api.get("BOOLEAN"):
                        print(f"[{usina_nome} - {unidade_nome}] Configuração RESET_ALARMES_AUTOMATICO.BOOLEAN não encontrada. Reset não acionado.")
                        continue
                    
                    call_api_reset_alarms(
                        api_base_url,
                        usina_nome,
                        unidade_nome,
                        conexao_clp_config,
                        reset_config_para_api
                    )
                else:
                    print(f"[{usina_nome} - {unidade_nome}] Nenhum alarme ativo detectado.")
        
        cycle_duration = time.perf_counter() - cycle_start_time
        print(f"\n===== FIM DO CICLO {cycle_count} (Duração do ciclo: {cycle_duration:.4f}s) =====")
        
        sleep_time = POLLING_INTERVAL_SECONDS - cycle_duration
        if sleep_time > 0:
            print(f"Aguardando {sleep_time:.4f} segundos...")
            time.sleep(sleep_time)
        else:
            print(f"Ciclo ({cycle_duration:.4f}s) excedeu o intervalo de polling ({POLLING_INTERVAL_SECONDS}s). Iniciando próximo ciclo imediatamente.")


if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\nMonitoramento interrompido pelo usuário.")
    except Exception as e:
        print(f"Erro fatal no loop principal: {e}")