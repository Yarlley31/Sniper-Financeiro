import sqlite3

conexao = sqlite3.connect('mercado_dolar.db')
cursor = conexao.cursor()

cursor.execute("SELECT MAX(preco), horario FROM cotacao")

resultado = cursor.fetchone()

maior_preco = resultado[0]
hora_registrada = resultado[1]

print("--- 📊 ANÁLISE DE MERCADO ---")
print(f"O pico máximo do Dólar foi: R$ {maior_preco:.4f}")
print(f"Registrado em: {hora_registrada}")

conexao.close()