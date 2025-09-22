# última aula do intensivão de Python - aula 4 - criação de site
# input do chat
# a cada mensagem enviada:
# - mostrar a mensagem que o usuário enviou no chat
# - enviar mensagem para a IA responder
# - aparece na tela a resposta da IA
# streamlit - biblioteca para criar sites simples - frontend e backend

import subprocess # permite executar comandos do sistema/terminal de dentro do Python
import importlib # permite trabalhar dinamicamente com imports
import sys # é o módulo que dá acesso a informações e funções do interpretador Python

# função para verificar e instalar automaticamente as bibliotecas necessárias
def ensure_package(pkg):
    try:
        importlib.import_module(pkg)
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

ensure_package("streamlit")
ensure_package("openai")
ensure_package("python-dotenv")

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv() # carrega as variáveis de ambiente do arquivo .env

openai_api_key = os.getenv("api_key") # pega a variável de ambiente api_key

if not openai_api_key:
    raise ValueError("A variável de ambiente 'api_key' não está definida. Por favor, defina-a no arquivo .env.")

client = OpenAI(
    api_key = openai_api_key
)

# obs.: entende markdown!
st.write("# Chatbot com IA - Intensivão de Python Hashtag Treinamentos")
st.write("Olá! Este é um chatbot simples usando Streamlit e a API da OpenAI. Envie uma mensagem para começar a conversar.")

# session state - para manter o estado do chat
if "lista_mensagens" not in st.session_state:
    print("inicializando a lista de mensagens")
    
    st.session_state["lista_mensagens"] = []

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    texto = mensagem["content"]
    st.chat_message(role).write(texto)

mensagem_usuario = st.chat_input("Envie sua mensagem:")

if mensagem_usuario:
    print("Usuário enviou a mensagem:")
    print(mensagem_usuario)
    
    # mostrar a mensagem do usuário no chat
    st.chat_message("user").write(mensagem_usuario)
    
    # adicionar a mensagem do usuário na lista de mensagens
    mensagem = {"role": "user", "content": mensagem_usuario}
    
    # append - adiciona no final da lista
    st.session_state["lista_mensagens"].append(mensagem)
    
    #resposta da IA, de fato, chamaria a API da OpenAI aqui
    resposta_modelo = client.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-3.5-turbo",
    )
    
    print("Resposta da IA, de fato:")
    print(resposta_modelo.choices[0].message.content)
    
    # resposta da IA (aqui, só um exemplo simples)
    resposta_ia = resposta_modelo.choices[0].message.content
    st.chat_message("assistant").write(resposta_ia)
    
    # criar a mensagem da IA
    mensagem_ia = {"role": "assistant", "content": resposta_ia}
    
    # adicionar a mensagem da IA na lista de mensagens
    st.session_state["lista_mensagens"].append(mensagem_ia)
    
    print(st.session_state["lista_mensagens"])