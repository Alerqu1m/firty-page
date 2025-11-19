from flask import Flask, render_template_string
import random
from datetime import datetime

app = Flask(__name__)

FRASES = [
    "Nunca é tarde para começar algo novo.",
    "Você é mais capaz do que imagina.",
    "Uma linha de código por dia já é progresso.",
    "Erros fazem parte da jornada.",
    "Respira fundo e tenta de novo.",
]

EMOJIS = ["🚀", "🔥", "🤖", "🎯", "🧠", "⚙️", "💡", "😎"]

CORES = [
    "#ff6b6b",
    "#1dd1a1",
    "#54a0ff",
    "#feca57",
    "#5f27cd",
    "#ff9ff3",
]

GRADIENTES = [
    "linear-gradient(135deg, #1f1c2c, #928dab)",
    "linear-gradient(135deg, #141e30, #243b55)",
    "linear-gradient(135deg, #373b44, #4286f4)",
    "linear-gradient(135deg, #3a1c71, #d76d77, #ffaf7b)",
    "linear-gradient(135deg, #283c86, #45a247)",
]

TITULOS = [
    "Site Aleatório da Madrugada",
    "Gerador de Vibes Aleatórias",
    "Portal das Mensagens Secretas",
    "Dashboard do Destino",
    "Página do Caos Organizado",
]


@app.route("/")
def index():
    frase = random.choice(FRASES)
    emoji = random.choice(EMOJIS)
    cor = random.choice(CORES)
    gradiente = random.choice(GRADIENTES)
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
                color: #f5f5f5;
            }
            .card {
                background: rgba(0, 0, 0, 0.35);
                border-radius: 18px;
                padding: 24px 28px;
                max-width: 480px;
                width: 90%;
                text-align: center;
                box-shadow: 0 16px 40px rgba(0, 0, 0, 0.6);
                border: 1px solid rgba(255, 255, 255, 0.1);
            }
            .emoji {
                font-size: 3rem;
                margin-bottom: 8px;
            }
            h1 {
                font-size: 1.4rem;
                margin-bottom: 12px;
                letter-spacing: 0.04em;
                text-transform: uppercase;
            }
            .frase {
                font-size: 1.1rem;
                margin-bottom: 16px;
                line-height: 1.4;
            }
            .tag {
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 6px 12px;
                border-radius: 999px;
                font-size: 0.8rem;
                background: rgba(0, 0, 0, 0.5);
                border: 1px solid rgba(255, 255, 255, 0.2);
                margin-bottom: 10px;
            }
            .dot {
                width: 10px;
                height: 10px;
                border-radius: 50%;
                background: {{ cor }};
            }
            .footer {
                margin-top: 8px;
                font-size: 0.75rem;
                opacity: 0.7;
            }
            .btn {
                display: inline-block;
                margin-top: 10px;
                padding: 8px 16px;
                border-radius: 999px;
                border: none;
                cursor: pointer;
                background: {{ cor }};
                color: #111;
                font-weight: 600;
                font-size: 0.85rem;
                text-decoration: none;
                transition: transform 0.08s ease, box-shadow 0.08s ease, filter 0.08s ease;
                box-shadow: 0 10px 18px rgba(0,0,0,0.4);
            }
            .btn:hover {
                transform: translateY(-1px);
                filter: brightness(1.05);
                box-shadow: 0 12px 24px rgba(0,0,0,0.6);
            }
            .btn:active {
                transform: translateY(0);
                box-shadow: 0 6px 12px rgba(0,0,0,0.5);
            }
        </style>
    </head>
    <body>
        <div class="card">
            <div class="emoji">{{ emoji }}</div>
            <h1>{{ titulo }}</h1>
            <div class="tag">
                <div class="dot"></div>
                <span>Site aleatório gerado em Python + Flask</span>
            </div>
            <p class="frase">{{ frase }}</p>
            <a href="/" class="btn">Gerar outra vibe 🔁</a>
            <div class="footer">
                Última geração: {{ agora }}
            </div>
        </div>
    </body>
    </html>
    """

    return render_template_string(
        html,
        frase=frase,
        emoji=emoji,
        cor=cor,
        gradiente=gradiente,
        titulo=titulo,
        agora=agora,
    )


if __name__ == "__main__":
    # debug=True só pra desenvolvimento
    app.run(debug=True)
