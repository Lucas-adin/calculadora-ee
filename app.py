from flask import Flask, render_template, request
from database import (
    salvar_avaliacao,
    criar_banco,
    contar_avaliacoes,
    media_pontuacoes,
    resumo_riscos
)

app = Flask(__name__)
PERGUNTAS = [
    "dados",
    "transparencia",
    "vies",
    "seguranca",
    "supervisao"
]

PONTUACAO = {
    "nao": 2,
    "parcial": 1,
    "sim": 0
}


@app.route("/")
def inicio():
    return render_template(
        "index.html", resultado=None
    )


@app.route("/calcular", methods=["POST"])
def calcular():
    respostas = {}
    total = 0

    for pergunta in PERGUNTAS:
        resposta = request.form.get(pergunta)

        if resposta not in PONTUACAO:
            return "Responda todas as perguntas.", 400

        respostas[pergunta] = resposta
        total += PONTUACAO[resposta]

    if total <= 3:
        nivel = "Baixo"
        mensagem = "O sistema apresenta baixo risco ético."
        recomendacao = "Mantenha o monitoramento e as boas práticas."

    elif total <= 6:
        nivel = "Médio"
        mensagem = "O sistema apresenta risco ético moderado."
        recomendacao = "Identifique e corrija os critérios que precisam de melhorias."

    else:
        nivel = "Alto"
        mensagem = "O sistema apresenta alto risco ético."
        recomendacao = "Realize uma revisão dos critérios éticos antes de utilizar o sistema."

    salvar_avaliacao(respostas, total, nivel)

    return render_template(
        "index.html",
        resultado=total,
        nivel=nivel,
        mensagem=mensagem,
        recomendacao=recomendacao
    )

@app.route("/dashboard")
def dashboard():
    criar_banco()

    return render_template(
        "dashboard.html",
        total=contar_avaliacoes(),
        media=media_pontuacoes(),
        riscos=resumo_riscos()
    )



if __name__ == "__main__":
    app.run(debug=False)
