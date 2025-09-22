import subprocess # permite executar comandos do sistema/terminal de dentro do Python
import importlib # permite trabalhar dinamicamente com imports
import sys # é o módulo que dá acesso a informações e funções do interpretador Python

# função para verificar e instalar automaticamente as bibliotecas necessárias
def ensure_package(pkg):
    try:
        importlib.import_module(pkg)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

ensure_package("pyautogui")
ensure_package("pandas")

import pyautogui # biblioteca para automação de tarefas (semelhante ao Puppeteer do Nodejs)
import pandas as pd # biblioteca para manipulação de dados
import time

# define tempo de espera entre os comandos do pyautogui
pyautogui.PAUSE = 0.5

pyautogui.press("win")
pyautogui.write("firefox")
pyautogui.press("enter")

# passo 1: entrar no sistema
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

# define um tempo de espera para o carregamento da página
time.sleep(3)

# passo 2: fazer login
pyautogui.press("tab")
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("sua senha")
pyautogui.press("tab")
pyautogui.press("enter")

time.sleep(3)

# pressupõe que o login foi feito bem sucedido e que a página de cadastro de produtos foi carregada corretamente

pyautogui.press("tab")

# passo 3: ler a lista de produtos
# lê a base de dados com pandas
tabela = pd.read_csv("produtos.csv", sep=",")

# print(tabela)

# passo 4: cadastrar os produtos
for linha in tabela.index:
    codigo = tabela.loc[linha, "codigo"] # .loc acessa uma linha e coluna específica
    marca = tabela.loc[linha, "marca"]
    tipo = tabela.loc[linha, "tipo"]
    categoria = tabela.loc[linha, "categoria"]
    preco_unitario = tabela.loc[linha, "preco_unitario"]
    custo = tabela.loc[linha, "custo"]
    obs = tabela.loc[linha, "obs"]

    # print(pyautogui.position())  # mostra x e y
    
    # pyautogui.press("home") # volta para o início do formulário
    pyautogui.scroll(10000) # rola a tela para o topo (10000 é um valor alto para garantir que a tela vá para o topo)
    
    time.sleep(1) # espera 1 segundo para garantir que a tela foi rolada para o topo

    pyautogui.click(x=732, y=260) # clica no campo "Código" (coordenadas x e y da tela)
    pyautogui.write(str(codigo)) # escreve o código do produto
    pyautogui.press("tab")
    pyautogui.write(str(marca)) # escreve a marca do produto
    pyautogui.press("tab")
    pyautogui.write(str(tipo)) # escreve o tipo do produto
    pyautogui.press("tab")
    pyautogui.write(str(categoria)) # escreve a categoria do produto
    pyautogui.press("tab")
    pyautogui.write(str(preco_unitario)) # escreve o preço unitário do produto
    pyautogui.press("tab")  
    pyautogui.write(str(custo)) # escreve o custo do produto
    pyautogui.press("tab")

    if not pd.isna(obs): # verifica se a observação não é NaN (Not a Number)
        pyautogui.write(obs) # escreve a observação do produto
        
    pyautogui.press("tab")
    pyautogui.press("enter") # clica no botão "Cadastrar"

    time.sleep(2) # espera 2 segundos para garantir que o produto foi cadastrado antes de iniciar o próximo