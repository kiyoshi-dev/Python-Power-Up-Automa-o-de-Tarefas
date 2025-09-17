import pyautogui #importa a biblioteca pyautogui
import time #importa a biblioteca time

pyautogui.PAUSE = 1 #define uma pausa de 1 segundo entre as ações

pyautogui.press('win') #pressiona a tecla 'win'
pyautogui.write('chrome') #escreve 'chrome'
pyautogui.press('enter') #pressiona a tecla 'enter'

pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')#escreve a url
pyautogui.press('enter') #pressiona a tecla 'enter'
time.sleep(3) #espera 3 segundos

pyautogui.click(x=650, y=477) #clica no campo de email
pyautogui.write('hatakekiyoshi2@gmail.com') #escreve o email
pyautogui.press('tab') #pressiona a tecla 'tab'
pyautogui.write('123456') #escreve a senha
pyautogui.press('enter') #pressiona a tecla 'enter'
time.sleep(3) #espera 3 segundos

import pandas

tabela = pandas.read_csv('produtos.csv') #lê o arquivo Produtos.csv
print(tabela) #imprime a tabela

for linha in tabela.index: #para cada linha na tabela
    pyautogui.click(x=613, y=328) #clica no campo código
    codigo = tabela.loc[linha, 'codigo'] #pega o código do produto
    pyautogui.write(codigo) #escreve o código do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    marca = tabela.loc[linha, 'marca'] #pega a marca do produto
    pyautogui.write(marca) #escreve a marca do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    tipo = (tabela.loc[linha, 'tipo']) #escreve o tipo do produto
    pyautogui.write(tipo) #escreve o tipo do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    categoria = (str(tabela.loc[linha, 'categoria'])) #escreve a categoria do produto
    pyautogui.write(categoria) #escreve a categoria do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    preco_unitario = (str(tabela.loc[linha, 'preco_unitario'])) #escreve o preço do produto
    pyautogui.write(preco_unitario) #escreve o preço do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    custo = (str(tabela.loc[linha, 'custo'])) #escreve o custo do produto
    pyautogui.write(custo) #escreve o custo do produto
    pyautogui.press('tab') #pressiona a tecla 'tab'
    obs = str(tabela.loc[linha, 'obs']) #escreve a observação do produto
    if obs != 'nan': #se a observação não for nula  
        pyautogui.write(obs) #escreve a observação do produto
    pyautogui.press('tab') #pressiona a tecla 'tab' 
    pyautogui.press('enter') #pressiona a tecla 'enter'
    pyautogui.scroll(10000) #roda a tela para cima
