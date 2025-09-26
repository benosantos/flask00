from flask import Flask, render_template  # importa Flask e função para renderizar HTML

app = Flask(__name__)  # cria o app

@app.route("/")  # rota principal
def home():
    return render_template("index.html")  # renderiza o arquivo index.html

@app.route("/sobre")  # rota /sobre
def sobre():
    return render_template("sobre.html")  # renderiza o arquivo sobre.html

@app.route("/saudacao/<nome>")  # rota com parâmetro
def saudacao(nome):
    return render_template("saudacao.html", nome=nome)  # envia 'nome' para o HTML

if __name__ == "__main__":  # executa só se rodar este arquivo direto
    app.run(debug=True)     # inicia o servidor

