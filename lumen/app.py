from flask import Flask, render_template

app = Flask(__name__)

# --- Rota Principal (Home) ---
@app.route('/')
def index():
    # Renderiza a sua página Home (index.html)
    # Você deve ter um arquivo 'index.html' na pasta 'templates'
    return render_template('index.html')

# --- Rota de Dashboard (com envio de dados) ---
@app.route('/dashboard')
def dashboard():
    # --- Dados fictícios para o Dashboard ---
    # Estes dados serão passados para o dashboard.html
    
    # Dados para GRÁFICO 1 e 3
    total_reconhecimentos = 2350
    acertos = 95 # Percentual de acertos
    erros = 5    # Percentual de erros
    
    # Dados para GRÁFICO 2 (Dicionário: Objeto: Contagem)
    objetos = {"Garrafa": 30, "Celular": 20, "Cadeira": 15, "Livro": 10, "Mesa": 25}
    
    # Dados para GRÁFICO 4 (Lista: Reconhecimentos por dia)
    reconhecimentos_dia = [50, 70, 65, 90, 110, 95, 130] # Seg a Dom
    
    # Dados para GRÁFICO 5 (Lista: Tempo de uso médio em minutos)
    tempo_uso = [40, 35, 20, 5, 50, 60, 45] # Seg a Dom
    
    return render_template(
        'dashboard.html',
        reconhecimentos_dia=reconhecimentos_dia,
        tempo_uso=tempo_uso,
        objetos=objetos,
        total_reconhecimentos=total_reconhecimentos,
        acertos=acertos,
        erros=erros
    )

# --- Exemplo de Rota de Monitoramento (Se existir) ---
@app.route('/monitoramento')
def monitoramento():
    return render_template('monitoramento.html')

# --- Exemplo de Rota de Sobre Nós (Se existir) ---
@app.route('/sobre')
def sobre():
    return render_template('sobre.html')

if __name__ == '__main__':
    app.run(debug=True)