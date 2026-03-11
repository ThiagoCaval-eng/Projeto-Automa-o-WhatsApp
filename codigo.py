# IMPORTS:

import pyautogui 
import time
import pandas
import pyperclip

# CONFIGURAÇÃO:

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True

# Importando a tabela de nomes:
tabela = pandas.read_csv('clientes.csv')

# Abre o navegador:
pyautogui.press('win')
pyautogui.write('opera')    
pyautogui.press('enter')

# Entra no WhatsApp:
pyautogui.write('whatsapp')
pyautogui.press('enter')
pyautogui.click(x=315, y=328)

# Criação da pasta para registrar envios:
total_clientes = len(tabela)
log = open("progresso.txt", "a")

# Inicio da contagem de tempo estimado:
inicio = time.time()

# Espera o WhatsApp abrir:
time.sleep(8)

# Digita o nome na pesquisa:
for linha in tabela.index:

    # Calculando o tempo estimado:
    tempo_decorrido = time.time() - inicio
    media_por_cliente = tempo_decorrido / (linha + 1)
    tempo_restante = media_por_cliente * (total_clientes - (linha + 1))
    tempo_restante_min = round(tempo_restante / 60)
    progresso = ((linha + 1) / total_clientes) * 100

    # Declarando as variaveis:
    nome = str(tabela.loc[linha, 'nome'])
    sobrenome = str(tabela.loc[linha, 'sobrenome'])

    if sobrenome != 'nan':
        nome_completo = f'{nome} {sobrenome}'
    else:
        nome_completo = nome

    mensagem = f'Boa tarde {nome}, tudo bem? Essa mensagem é um teste, ignore!'

    # Pesquisando o nome do cliente:
    pyautogui.click(x=214, y=190)
    pyautogui.hotkey('ctrl', 'a')
    pyautogui.press('backspace')
    pyperclip.copy(nome_completo)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)

    # Mandando a mensagem: 
    pyautogui.click(x=282, y=371)
    pyperclip.copy(mensagem)
    pyautogui.hotkey('ctrl', 'v')
    pyautogui.press('enter')

    # Registrando envio da mensagem:
    print('---------------------------')
    print(f'Mensagem {linha+1}/{total_clientes}')
    print(f'Cliente: {nome_completo}')
    print(f'Progresso: {round(progresso,1)}%')
    print(f'Tempo restante estimado: {tempo_restante_min} minutos')
    print('---------------------------')


    # Confirmando envio da mensagem:
    log.write(f'Mensagem enviada para {nome_completo}\n')
    log.flush()

    # Volta para o começo
    time.sleep(1)
log.close()