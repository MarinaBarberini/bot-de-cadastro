    #bibriotalas

import pyautogui
import time
import pandas

 #press, click, write, hotkey!! funcoes dele
    
pyautogui.PAUSE = 1  #  COOLDOWN
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" #pq o link e mt gigantesci


# cadastro da empresa (passo 1, entrar no sistema)
#2- fazer login 19.95   
#3 ABRIR abase de dados
#4 cadastrar um pofduto
#repetir o 4 ate acavbar a lista de produtos

#-----------passo 1!--------------
#abrir o navegaodor
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

time.sleep(2)

pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
    #cooldown site carregar
time.sleep(5) 


#entremos no site
#parte 2 - login!
#clicar no campo deemail
pyautogui.click(x=562, y=417)
pyautogui.write("pythonimpressionador@gmail.com")

pyautogui.press("tab")
pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)

    #cadastrsndo as infos! parte 3 (provavel laço for)
    #abrir a base de dados 

tabela = pandas.read_csv("produtos.csv")
print(tabela)

#cadastrar e repetir ate acabar!
#codigo
for linha in tabela.index:  #p cada indice
 codigo = str(tabela.loc[linha, "codigo"])
 pyautogui.click(x=565, y=297)
 pyautogui.write(codigo)
 pyautogui.press("tab")
#marca
 marca = str(tabela.loc[linha, "marca"])
 pyautogui.write(marca)
 pyautogui.press("tab")
#tipo
 tipo = str(tabela.loc[linha, "tipo"])
 pyautogui.write(tipo)
 pyautogui.press("tab")
#cxategoroa
 categoria = str(tabela.loc[linha, "categoria"])
 pyautogui.write(categoria)
 pyautogui.press("tab")
 #´preco
 preco = str(tabela.loc[linha, "preco_unitario"])
 pyautogui.write(preco)
 pyautogui.press("tab")
#custo
 custo = str(tabela.loc[linha, "custo"])
 pyautogui.write(custo)
 pyautogui.press("tab")
#obs
 obs = str(tabela.loc[linha, "obs"])
 if obs != "nan":
    pyautogui.write(obs)
#ir pe envoar
 pyautogui.press("tab")
 pyautogui.press("enter")

 pyautogui.scroll(1000)
 pyautogui.click(x=555, y=296)

#passo 5 (repetir)  
