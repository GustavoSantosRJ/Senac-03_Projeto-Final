Parte 1 - tarefa 1: "...liste pelo menos seis problemas que você encontrou na base."
Resposta:
1. Espaços excedentes antes e depois de ocorrências em diversos campos do CSV.
2. Valores em minúsculo em algumas ocorrências.
3. Acentuação faltando em algumas ocorrências dos campos UF e LOCALIDADE.
4. Campo REGIÃO não padronizado (ex.: "CENTRO - OESTE" ao invés de "CENTRO-OESTE").
5. Campo DESTINATARIO indicando envio para Estado ("SES") embora a localidade fosse uma cidade.
6. Campos VALOR UNITÀRIO e VALOR TOTAL não preenchidos.

Parte 1 - Tarefa 4:"... decida o que fazer com a linha sem quantidade e registre a decisão e o motivo..."
Resposta:
Entendemos que existe um problema grave de qualidade nos campos QUANTIDADE, VALOR UNITÁRIO e VALOR TOTAL, pois além dos já mencionados valores nulos nesses campos, em mais de dois terços deles o VALOR TOTAL não corresponde à multiplicação da QUANTIDADE pelo VALOR UNITÁRIO. Por este motivo optamos por não mexer nesses campos, manter a linha sem quantidade e solicitar aos responsáveis uma auditoria nesses dados. Adicionalmente acreditamos que com a base atual é possível fazermos análises e acreditar nas proporções apresentadas por tais campos.


Parte 1 - tarefa 5: "...quais regiões receberam mais, quais são os cinco estados que mais receberam e em que mês cada programa teve seu pico.."
Resposta:
A Região SUL foi a que mais recebeu medicamentos, aproximadamente 20k, seguida pela regiaão SUDESTE. O estado que mais recebeu foi O RIO GRANDE DO SUL (8.670), seguido por MATO GROSSO, SÃO PAULO, SANTA CATARINA e PARANÁ. O pico de envios foi no mês de agosto de 2020, correspondendo a um outlier do programa COVID-19 que optamos por manter.

Parte 1 - tarefa 6: "...escreva três linhas justificando a escolha de três grupos."
Resposta:
Criamos os 3 grupos conforme o solicitado: Baixa, Média e Alto volume. Comparamos com o Sillouette que dividiu em 6 grupos e concluímos que os 3 grupos são mais fáceis de agrupar os valores enviados para cada UF.