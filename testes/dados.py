leituras = {
    "CGH APARECIDA": {
        "ip": "100.110.212.125",
        "port": 8010,
        "CLPS":{
            "UG-01": {
                'conexao': {'ip': '192.168.10.2', 'port': 502}, 
                'leituras': {
                    "REAL": {"UHLM Pressão Óleo": 13289, "Turbina posição do distribuidor": 13317},
                    "INT": {"Turbina Velocidade": 13321, "Turbina Vazão": 13323},
                },
                "alarmes":{
                    "BOOLEAN": {
                        "[01.00] - PCP-U1 - Botão de Emergência Acionado": 24289,
                        "[01.01] - PCP-U1 - Botão de Emergência Acionado - SuperSEP": 24290,
                    }
                },
                "comandos":{
                    "BOOLEAN": {
                        "Reset SuperSEP": 12850,
                        "CalaSirene SuperSEP": 12852,
                    }
                }
            }
        }
    },
    "CGH FAE": {
        "ip": "100.106.33.66",
        "port": 8010,
        "CLPS":{
                "UG-01": {
                    'conexao': {'ip': '192.168.10.2', 'port': 502}, 
                    'leituras': {
                        "REAL": {"Turbina posição do distribuidor": 13317, "Turbina Velocidade": 13321},
                        "INT": {"Turbina Velocidade": 13321, "Turbina Vazão": 13323},
                    },
                    "alarmes":{
                        "BOOLEAN": {
                            "[01.00] - PCP-U1 - Botão de Emergência Acionado": 24289,
                            "[01.01] - PCP-U1 - Botão de Emergência Acionado - SuperSEP": 24290,
                        }
                    },
                    "comandos":{
                        "BOOLEAN": {
                            "Reset SuperSEP": 12850,
                            "CalaSirene SuperSEP": 12852,
                        }
                    }
                },
                "UG-02": {
                    'conexao': {'ip': '192.168.10.3', 'port': 502}, 
                    'leituras': {
                        "REAL": {"UHLM Pressão Óleo": 13289, "Turbina posição do distribuidor": 13317},
                        "INT": {"Turbina Velocidade": 13321, "Turbina Vazão": 13323},
                    },
                    "alarmes":{
                        "BOOLEAN": {
                            "[01.00] - PCP-U1 - Botão de Emergência Acionado": 24289,
                            "[01.01] - PCP-U1 - Botão de Emergência Acionado - SuperSEP": 24290,
                        }
                    },
                    "comandos":{
                        "BOOLEAN": {
                            "Reset SuperSEP": 12850,
                            "CalaSirene SuperSEP": 12852,
                        }
                    }
                }
        }
    },
}