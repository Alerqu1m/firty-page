from flask import Flask, render_template_string
import random
from datetime import datetime

app = Flask(__name__)

NOME = "Eduarda"

FRASES_CARINHO = [
    "Você não faz ideia do quanto deixa meus dias mais leves. 💕",
    "Se eu pudesse escolher de novo, escolheria você todas as vezes.",
    "Seu sorriso é o meu lugar favorito no mundo. 😌✨",
    "Você é a melhor parte dos meus dias, mesmo quando eles estão difíceis.",
    "Com você, até os momentos simples ficam especiais.",
    "Obrigada por existir na minha vida, de um jeito que só você consegue. 💖",
    "Nem todas as palavras do mundo explicam o quanto você é importante pra mim.",
    "Se eu pudesse, colocaria um pouquinho de você em cada dia, só pra ele ficar perfeito.",
]

MISSOES_FOFAS = [
    "Missão: me mandar uma mensagem agora dizendo algo aleatório, só pra eu sorrir. 🥺",
    "Missão: lembrar de um momento nosso que te fez rir muito e me contar depois.",
    "Missão: escolher um filme pra gente ver juntinho e já me avisar qual. 🎬",
    "Missão: me mandar um áudio com risada sua, porque eu amo ouvir. 😂",
    "Missão: cuidar um pouquinho de você mesma hoje (beber água, descansar, respirar). 💧",
    "Missão: mandar um emoji que represente como você está se sentindo agora.",
    "Missão: me pedir um abraço (mesmo de longe), porque eu nunca vou recusar. 🤗",
]

EMOJIS = ["💖", "💘", "💝", "🌷", "✨", "🫶", "💫", "🌸"]

GRADIENTES = [
    "linear-gradient(135deg, #ff9a9e, #fecfef)",
    "linear-gradient(135deg, #fbc2eb, #a6c1ee)",
    "linear-gradient(135deg, #ffecd2, #fcb69f)",
    "linear-gradient(135deg, #fddb92, #d1fdff)",
    "linear-gradient(135deg, #fda085, #f6d365)",
]

COR_DESTAQUE = [
    "#ff6b9d",
    "#ff8fb1",
    "#ffb3c6",
    "#ff6f91",
    "#ff99ac",
]

TITULOS = [
    "Um cantinho só seu 💌",
    "Oi, Eduarda, isso é pra você 💖",
    "Alguém aí te ama (muito) 😌",
    "Pequeno pacote de carinho pra você 💝",
    "Você merece um sorriso agora ✨",
]


@app.route("/")
def index():
    frase = random.choice(FRASES_CARINHO)
    missao = random.choice(MISSOES_FOFAS)
    emoji = random.choice(EMOJIS)
    gradiente = random.choice(GRADIENTES)
    cor = random.choice(COR_DESTAQUE)
    titulo = random.choice(TITULOS)
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    html = """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>{{ titulo }}</title>
        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }
            body {
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                background: {{ gradiente }};
                color: #3b2834;
            }
            .card {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 22px;
                padding: 26px 30px 24px;
                max-width: 520px;
                width: 90%;
                text-align: center;
                box-shadow: 0 18px 40px rgba(0, 0, 0, 0.2);
                border: 1px solid rgba(255, 255, 255, 0.9);
                position: relative;
                overflow: hidden;
            }
            .card::before {
                content: "";
                position: absolute;
                inset: -40%;
                background:
                    radial-gradient(circle at 0 0, rgba(255, 182, 193, 0.4), transparent 55%),
                    radial-gradient(circle at 100% 0, rgba(186, 220, 255, 0.4), transparent 55%);
                opacity: 0.9;
                pointer-events: none;
            }
            .content {
                position: relative;
                z-index: 1;
            }
            .emoji {
                font-size: 3.2rem;
                margin-bottom: 8px;
            }
            h1 {
                font-size: 1.6rem;
                margin-bottom: 6px;
            }
            .subtitle {
                font-size: 0.9rem;
                opacity: 0.7;
                margin-bottom: 16px;
            }
            .tag {
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 6px 12px;
                border-radius: 999px;
                font-size: 0.8rem;
                background: rgba(255, 240, 245, 0.9);
                border: 1px solid rgba(0, 0, 0, 0.06);
                margin-bottom: 14px;
            }
            .dot {
                width: 10px;
                height: 10px;
                border-radius: 50%;
                background: {{ cor }};
            }
            .frase {
                font-size: 1.05rem;
                margin-bottom: 16px;
                line-height: 1.5;
            }
            .section-title {
                font-size: 0.9rem;
                text-transform: uppercase;
                letter-spacing: 0.1em;
                margin-bottom: 4px;
                opacity: 0.7;
            }
            .missao {
                font-size: 0.95rem;
                background: rgba(255, 245, 248, 0.9);
                border-radius: 14px;
                padding: 10px 12px;
                border: 1px dashed rgba(0, 0, 0, 0.08);
                margin-bottom: 10px;
            }
            .footer {
                margin-top: 8px;
                font-size: 0.75rem;
                opacity: 0.7;
            }
            .btn {
                display: inline-block;
                margin-top: 12px;
                padding: 8px 18px;
                border-radius: 999px;
                border: none;
                cursor: pointer;
                background: {{ cor }};
                color: #fff;
                font-weight: 600;
                font-size: 0.88rem;
                text-decoration: none;
                transition: transform 0.08s ease, box-shadow 0.08s ease, filter 0.08s ease;
                box-shadow: 0 10px 18px rgba(0,0,0,0.25);
            }
            .btn:hover {
                transform: translateY(-1px);
                filter: brightness(1.05);
                box-shadow: 0 12px 24px rgba(0,0,0,0.3);
            }
            .btn:active {
                transform: translateY(0);
                box-shadow: 0 6px 12px rgba(0,0,0,0.25);
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="content">
                <div class="emoji">{{ emoji }}</div>
                <h1>{{ titulo }}</h1>
                <div class="subtitle">Feito especialmente para você, {{ nome }} 💗</div>

                <div class="tag">
                    <div class="dot"></div>
                    <span>Alguém que te ama muito preparou isso aqui. 👀</span>
                </div>

                <p class="frase">{{ frase }}</p>

                <div class="section-title">Missão fofinha do dia</div>
                <div class="missao">{{ missao }}</div>

                <a href="/" class="btn">Ganhar outro carinho 💝</a>

                <div class="footer">
                    Gerado em: {{ agora }}
                </div>
            </div>
        </div>
    </body>
    </html>
    """

    return render_template_string(
        html,
        titulo=titulo,
        gradiente=gradiente,
        cor=cor,
        frase=frase,
        missao=missao,
        emoji=emoji,
        nome=NOME,
        agora=agora,
    )


if __name__ == "__main__":
    app.run(debug=True)
