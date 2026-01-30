
'''
O Modbus TCP é sequencial, ou seja, ele executa uma requisição e espera a resposta antes de enviar a próxima.

'''
'''

1) Consumir o limite de sessões TCP do CLP
2) Gerar “churn” de conexão (abre/fecha/reconecta em rajadas)
3) Saturar o “servidor Modbus” do CLP por taxa de requisições (RPS/PPS)
4) Causar fila interna no CLP (um cliente monopoliza a atenção)
5) Induzir retransmissão TCP (perda/filas) e amplificar com retries
6) Criar mais de um processo/instância sem perceber (duplicação de polling)
'''
'''
Observei e posso melhorar:

1) Ler mais registradores em cada requisição, para isso vou ter que usar um array e ver se a lib permite, sendo assim, vou alterar
todo a estrutura das leituras. Dai surger outro problema, que é qual o tamanho máximo de leitura que posso fazer para não atingir o limite do buffer do CLP e da API ou o protocolo TCP?

2) Não fechar as conexões a da 30 segundos, no entanto, eu preciso ler uns 120 registradores a cada 30 segundos, a vm onde está o COG vê os CLP's pela
API, o COG só faz uma conexão usando o flask em uma thread, tirando os testes que faço na minha máquina, 99% das vezes a API vai receber uma conexão a cada
30 segundos, a VPN é uma rede interna que podemos medir como ela se comporta com a latência e quantidade de dados. Mas ai surge outro problema, é interssante
manter a conexão sempre aberta e nunca fechar? também podemos usar um configuração que mantém apenas 1 conexão aberta tipo singleton e alimenta outras
possíveis conexões com o cache da que está aberta.

3) vamos implementar um log de tempo e uso de memória para identificar gargalos da API.

Por último, o gil do python é um problema para concorrência, mas não quero fazer multiplas conexões, essa api não servir 1000 pessoas ou ser vendida, ou alimentar
um site com multiplos usuários, mas qual a vantagem de usar outra linguagem como Go ou Rust? sei que vc facilmente cria um executável e tal, mas lembrando que não quero estabelecer multiplas conexões ao mesmo tempo, apenas 1 a cada 30 segundos ou no máximo 3 ao mesmo tempo, alias vou ter que implementar a observabilidade disso melhorando o endpoint /diagnostics, para retornar os logs de tempo e uso de memória.

Alias, lembrei de outro ponto, esses logs podem ser um gargalo, pq abrir e fechar arquivos pode ser custoso, até implementei um rotating file handler, é bom testar isso.


Se tiver faltando algo, me diga.
'''