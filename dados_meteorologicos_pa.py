import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime 

def carg_dados(arquivo):
  dados = []

  with open(arquivo, 'r') as csv:
    next(csv) #pula o cabeçalho para conseguir transformar os tipos

    for linha in csv:
      aux = linha[:-1].split(',') #retirar o \n + separador de vírgulas

      data = datetime.strptime(aux[0], '%d/%m/%Y') 
      precip = float(aux[1])
      maxima = float(aux[2])
      minima = float(aux[3])
      um_relativa = float(aux[6])
      vel_vento = float(aux[7])

      dados.append({ 
          'data': data,
          'precipitacao': precip,
          'temp_max': maxima,
          'temp_min': minima,
          'umidade': um_relativa,
          'velocidade_vento': vel_vento
      }) #coluna de horas de insolação e temperatura média não foram escolhidas
  return dados

  dados_climaticos = carg_dados('Anexo_Arquivo_Dados_Projeto_Logica_e_programacao_de_computadores.csv') 

#-------------------------------------------------------------------------------------------------------------

def validacao(mensagem, minimo, maximo): 
  while True: 
    try:
      valor = int(input(mensagem))
      if minimo <= valor <= maximo:
        return valor
      else:
        print(f'Valor deve estar entre {minimo} e {maximo}.')
    except:
      print('Valor inválido. Informe novamente: ')

print('\n------------------------------------------\n')
print('             D A S H B O A R D')
print('\n------------------------------------------\n')
mes_inicial = validacao('Informe o mês inicial que gostaria de visualizar (1 a 12): ', 1, 12)
ano_inicial = validacao('Informe o ano inicial que gostaria de visualizar (1961 a 2016): ', 1961, 2016)
mes_final = validacao('Informe o mês final que gostaria de visualizar (1 a 12): ', 1, 12)
ano_final = validacao('Informe o ano final que gostaria de visualizar (1961 a 2016): ', 1961, 2016)

data_inicial = datetime(ano_inicial, mes_inicial, 1)
data_final = datetime(ano_final, mes_final, 28)

#-------------------------------------------------------------------------------------------------------------

def filtro_intervalo(dados, data_inicial, data_final):
  filtro = []

  for item in dados:
    if data_inicial <= item['data'] <= data_final:
      filtro.append(item)
  return filtro


print('\n------------------------------------------\n')
print('           MENU DE VISUALIZAÇÃO')
print('\n------------------------------------------\n')
print('1 - Todos os dados')
print('2 - Apenas os dados de precipitação')
print('3 - Apenas os dados de temperatura')
print('4 - Apenas os dados de umidade e vento')

while True:
  opcao = input('Escolha 1, 2, 3 ou 4: ')
  match opcao: 
    case "1":
      print('\n------------------------------------------\n')
      print('             DADOS GERAIS')
      print('\n------------------------------------------\n')

      visualizacao = filtro_intervalo(dados_climaticos, data_inicial, data_final)
      if len(visualizacao) == 0:
          print('Não houveram dados para o período solicitado.')
      else:
        for item in visualizacao:
          data_formatada = item['data'].strftime('%d/%m/%Y')
          print(f'Data: {data_formatada} | Precipitação: {item['precipitacao']} mm | Temperatura Mínima: {item['temp_min']} °C | Temperatura Máxima: {item['temp_max']} °C | Umidade: {item['umidade']}% | Velocidade do vento: {item['velocidade_vento']} m/s')

      break
    case "2":
      print('\n------------------------------------------\n')
      print('          DADOS DE PRECIPITAÇÂO')
      print('\n------------------------------------------\n')

      visualizacao = filtro_intervalo(dados_climaticos, data_inicial, data_final)
      if len(visualizacao) == 0:
          print('Não houveram dados para o período solicitado.')
      else:
        for item in visualizacao:
          data_formatada = item['data'].strftime('%d/%m/%Y')
          print(f'Data: {data_formatada} | Precipitação: {item['precipitacao']} mm')

      break
    case "3":
      print('\n------------------------------------------\n')
      print('           DADOS DE TEMPERATURA')
      print('\n------------------------------------------\n')

      visualizacao = filtro_intervalo(dados_climaticos, data_inicial, data_final)
      if len(visualizacao) == 0:
          print('Não houveram dados para o período solicitado.')
      else:
        for item in visualizacao:
          data_formatada = item['data'].strftime('%d/%m/%Y')
          print(f'Data: {data_formatada} | Temperatura Mínima: {item['temp_min']} °C | Temperatura Máxima: {item['temp_max']} °C')

      break
    case "4":
      print('\n------------------------------------------\n')
      print('         DADOS DE UMIDADE E VENTO')
      print('\n------------------------------------------\n')

      visualizacao = filtro_intervalo(dados_climaticos, data_inicial, data_final)
      if len(visualizacao) == 0:
          print('Não houveram dados para o período solicitado.')
      else:
        for item in visualizacao:
          data_formatada = item['data'].strftime('%d/%m/%Y')
          print(f'Data: {data_formatada} | Umidade: {item['umidade']}% | Velocidade do vento: {item['velocidade_vento']} m/s')

      break
    case _:
      print('Opção inválida. Informe novamente: ')

#-------------------------------------------------------------------------------------------------------------

def mes_mais_chuvoso(dados):
  precip_mensal = {}

  for item in dados:
    chave = (item['data'].year, item['data'].month) #cria uma chave com ano e mês
    precip_mensal[chave] = precip_mensal.get(chave,0) + item['precipitacao'] #adiciona ao dicionário o mês e ano + a precipitação

  mes_max = max(precip_mensal, key=precip_mensal.get) #descobrir com max qual mês choveu mais
  max_precip = precip_mensal[mes_max] #valor max de precipitação
  return mes_max, max_precip

mes_ano, total = mes_mais_chuvoso(dados_climaticos) #mes e ano + total executa a função
ano, mes = mes_ano #separar a tupla

meses = {
   1: 'Janeiro',
   2: 'Fevereiro',
   3: 'Março',
   4: 'Abril',
   5: 'Maio',
   6: 'Junho',
   7: 'Julho',
   8: 'Agosto',
   9: 'Setembro',
   10: 'Outubro',
   11: 'Novembro',
   12: 'Dezembro'}

print('\n------------------------------------------\n')
print('            MÊS MAIS CHUVOSO')
print('\n------------------------------------------\n')
print(f'{meses[mes]} foi o mês com a maior precipitação, totalizando {total:.2f} mm')

def medias_temp_min(dados, mes):
  medias = {}

  for ano in range (2006,2017): #2006 a 2016
    temperaturas_min = [
        item['temp_min']
        for item in dados
          if item['data'].year == ano and item['data'].month == mes #filtro para o mês escolhido no range de ano
    ]

    chave = f'{meses[mes]}{ano}' #cria uma chave combinando o mês escolhido e o ano
    if len(temperaturas_min) > 0:
      medias[chave] = np.mean(temperaturas_min) #alguns meses não possuem valores, tive que desconsiderar do cálculo
    else:
      medias[chave] = None
  return medias

#-------------------------------------------------------------------------------------------------------------

mes_escolhido = validacao('Informe o mês que gostaria de visualizar (1 a 12): ', 1, 12)
visualizacao_medias = medias_temp_min(dados_climaticos, mes_escolhido)

print('\n------------------------------------------\n')
print('       MÉDIA DA TEMPERATURA MÍNIMA')
print('\n------------------------------------------\n')

for chave, valor in visualizacao_medias.items():
  if valor is None:
    print(f'{chave}: Não houve valores para este mês')
  else:
    print(f'{chave}: {valor:.2f} °C')

anos = []
valores = []

for chave, valor in visualizacao_medias.items():
  if valor is not None: #matplot não aceita valor nulo
    anos.append(chave[-4:]) #pega só os 4 dígitos (ano) para aparecer no gráfico
    valores.append(valor)

plt.figure(figsize=(10, 5)) #ampliar gráfico
plt.bar(anos, valores, width = 0.7, color = 'lightskyblue') #modificar cor e largura
plt.ylim(13.5,18.5) #novo início do eixo y
plt.yticks(np.arange(13.5, 18.5, 0.5)) #aumentar n° de ticks
plt.xlabel('Ano')
plt.ylabel('Temperatura Mínima')
plt.title(f'Média da Temperatura Mínima de {meses[mes_escolhido]} (2006 a 2016)')
plt.show()

valores_n_nulo = [valor for valor in visualizacao_medias.values() if valor is not None]
media_geral = np.mean(valores_n_nulo)
print(f'Média geral da temperatura mínima do mês de {meses[mes_escolhido]} durante o período de 2006 a 2016: {media_geral:.2f} °C')
