# 🎯 Sniper Financeiro & Dashboard

Um sistema de monitoramento de ativos financeiros em tempo real, com pipeline de dados completo: **Coleta (API) -> Armazenamento (SQL) -> Visualização (Web Dashboard)**.

## 🚀 Funcionalidades
* **Monitoramento em Tempo Real:** Script Python que consulta a API de cotações a cada 30 segundos.
* **Persistência de Dados:** Histórico de preços salvo automaticamente em banco SQLite.
* **Alertas:** Lógica de "Sniper" que avisa no terminal quando o preço atinge um alvo de compra.
* **Web Dashboard:** Interface web em Flask que gera gráficos dinâmicos com Matplotlib para análise visual.

## 🛠 Tecnologias Utilizadas
* **Python 3.x**
* **Requests** (Consumo de API REST)
* **SQLite** (Banco de Dados Relacional)
* **Matplotlib** (Geração de Gráficos e Data Viz)
* **Flask** (Servidor Web para o Dashboard)

## 📦 Como rodar

### 1. Instale as dependências
```bash
  pip install requests matplotlib flask
```

### 2. Inicie o Coletor de Dados (Backend)
<p>Em um terminal, rode o script que alimenta o banco:</p>

```bash
  pip install requests matplotlib flask
```

### 3. Inicie o Dashboard (Frontend)
<p>Em <strong>outro</strong> terminal, rode o servidor web:</p>

```bash
  python site_financeiro.py
```