import sqlite3
import matplotlib.pyplot as plt

conexao = sqlite3.connect('mercado_bitcoin.db')
cursor = conexao.cursor()

cursor.execute("SELECT horario, preco FROM cotacao ORDER BY id ASC")
dados = cursor.fetchall()

horarios = []
precos = []

print(f"Lendo {len(dados)} registros do banco...")

for linha in dados:
    # linha[0] é o horário (Texto), linha[1] é o preço (Float)
    hora_formatada = linha[0].split(' ')[1]
    horarios.append(hora_formatada)
    precos.append(linha[1])

plt.figure(figsize=(10, 6))
plt.plot(horarios, precos, marker='o', linestyle='-', color='green', label="Bitcoin (BTC)")

plt.title('Variação do Bitcoin em Tempo Real')
plt.xlabel('Horário')
plt.ylabel('Preço (R$)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()


nome_arquivo = 'grafico_bitcoin.png'
plt.savefig(nome_arquivo)
print(f"✅ Gráfico salvo com sucesso: {nome_arquivo}")