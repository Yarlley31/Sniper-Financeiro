from flask import Flask, Response
import sqlite3
import io
import matplotlib.pyplot as plt
import matplotlib

matplotlib.use('Agg')

app = Flask(__name__)

def pegar_dados_do_banco():
    conexao = sqlite3.connect('mercado_bitcoin.db')
    cursor = conexao.cursor()
    cursor.execute("SELECT horario, preco FROM cotacao ORDER BY id DESC LIMIT 20")  # Pega só os últimos 20
    dados = cursor.fetchall()
    conexao.close()

    dados.reverse()
    return dados

@app.route('/')
def pagina_principal():
    return """
        <html>
            <head>
                <title>Sniper de Cotações 🎯</title>
                <meta http-equiv="refresh" content="30"> <style>
                    body { font-family: sans-serif; text-align: center; background-color: #f4f4f9; }
                    h1 { color: #333; }
                    .container { background: white; padding: 20px; border-radius: 10px; display: inline-block; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
                </style>
            </head>
            <body>
                <br>
                <div class="container">
                    <h1>💰 Monitoramento de Bitcoin</h1>
                    <p>Últimas 20 atualizações em tempo real</p>
                    <img src="/grafico_dinamico.png" alt="Gráfico BTC">
                    <br><br>
                    <button onclick="window.location.reload()">🔄 Atualizar Agora</button>
                </div>
            </body>
        </html>
        """

@app.route('/grafico_dinamico.png')
def gerar_grafico():
    # 1. Pega os dados
    dados = pegar_dados_do_banco()

    horarios = [linha[0].split(' ')[1] for linha in dados] # Só a hora
    precos = [linha[1] for linha in dados]

    # 2. Cria o gráfico na memória (não salva arquivo no PC)
    plt.figure(figsize=(10, 6))
    plt.plot(horarios, precos, marker='o', linestyle='-', color='orange', label='Bitcoin (BTC)')  # Mudei pra laranja (cor do BTC)

    plt.title('Variação Recente do Bitcoin')
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()

    # 3. Transforma o gráfico em bytes para enviar pro navegador
    img_bytes = io.BytesIO()
    plt.savefig(img_bytes, format='png')
    img_bytes.seek(0)

    return Response(img_bytes.getvalue(), mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True, port=5001)