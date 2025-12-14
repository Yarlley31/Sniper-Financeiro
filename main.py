import requests
import time
import sqlite3
from datetime import datetime

def iniciar_banco():
    conexao = sqlite3.connect('mercado_bitcoin.db')
    cursor = conexao.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cotacao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            moeda TEXT,
            preco REAL,
            horario TEXT
        )
    ''')

    conexao.commit()
    conexao.close()


def salvar_preco(moeda ,valor, horario):
    conexao = sqlite3.connect('mercado_bitcoin.db')
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO cotacao (moeda, preco, horario)  VALUES (?, ?, ?)", (moeda, valor, horario))

    conexao.commit()
    conexao.close()
    print("Salvo no banco de dados")


def pegar_cotacao(moeda_origem, moeda_destino):
    # link da API
    url = f"https://economia.awesomeapi.com.br/json/last/{moeda_origem}-{moeda_destino}"

    try:
        reposta = requests.get(url)

        # se o site respondeu "OK"
        if reposta.status_code == 200:
            dados = reposta.json()

            chave = f"{moeda_origem}{moeda_destino}"
            cotacao_atual = float(dados[chave]['bid'])

            return cotacao_atual
        else:
            return None
    except Exception as e:
        print(f"Erro: {e}")
        return None


iniciar_banco()
print("--- 🕵️ SNIPER DE COTAÇÕES INICIADO ---")
while True:
    moeda_base = "BTC"
    moeda_alvo = "BRL"
    preco = pegar_cotacao(moeda_base, moeda_alvo)

    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if preco:
        print(f'[{agora}] Bitcoin atual: R$ {preco:.2f}')

        salvar_preco(f"{moeda_base}-{moeda_alvo}", preco, agora)

        if preco < 480000.00:
            print("🚨 OPA! BAIXOU! HORA DE COMPRAR! 🚨")

    time.sleep(30)