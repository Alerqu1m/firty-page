# -*- coding: utf-8 -*-
import tkinter as tk
import random

# >>>>>> TROCA AQUI PELO NOME DELA <<<<<<
NOME_NAMORADA = "Maria"  # exemplo: "Maria", "Giovana", etc.
SEU_NOME = "Alonso"      # se quiser, coloca o seu nome aqui


class LoveRPGApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title(f"Para {NOME_NAMORADA} 💖 - v2")
        self.resizable(False, False)
        self.geometry("900x650")  # janela maior
        self.minsize(900, 650)  # não deixa ficar menor que isso

        # Canvas para fundo e corações
        self.canvas = tk.Canvas(self, width=720, height=260, bg="#1b1b2f", highlightthickness=0)
        self.canvas.pack(side="top", fill="x")

        # Título
        self.label_titulo = tk.Label(
            self,
            text=f"A Aventura de {NOME_NAMORADA}",
            font=("Arial", 18, "bold"),
            fg="#ffb6c1",
            bg="#1b1b2f",
        )
        self.canvas.create_window(360, 30, window=self.label_titulo)

        # “Personagens” simples (podemos trocar depois por imagens)
        self.player = self.canvas.create_rectangle(180, 140, 230, 210, fill="#4da6ff", outline="")
        self.canvas.create_text(205, 220, text=SEU_NOME, fill="white", font=("Arial", 10, "bold"))

        self.girlfriend = self.canvas.create_rectangle(490, 140, 540, 210, fill="#ff6fa3", outline="")
        self.canvas.create_text(515, 220, text=NOME_NAMORADA, fill="white", font=("Arial", 10, "bold"))

        # Área de história
        frame_historia = tk.Frame(self, bg="#fef6ff")
        frame_historia.pack(side="top", fill="both", expand=False)  # <- sem expand=True

        self.texto_historia = tk.Text(
            frame_historia,
            wrap="word",
            width=90,
            height=12,  # 12 linhas já fica bem grande e sobra espaço pros botões
            bg="#fff0f6",
            fg="#333333",
            font=("Arial", 14),  # fonte maior
            bd=0,
            padx=14,
            pady=14,
        )

        self.texto_historia.pack(side="top", fill="both", expand=True, padx=10, pady=(10, 5))
        self.texto_historia.config(state="disabled")

        # Botões
        frame_botoes = tk.Frame(self, bg="#fef6ff")
        frame_botoes.pack(side="bottom", fill="x", pady=5)

        self.btn_proximo = tk.Button(
            frame_botoes,
            text="Próximo capítulo ➜",
            command=self.proximo_capitulo,
            bg="#ff6fa3",
            fg="white",
            activebackground="#ff8db8",
            activeforeground="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=10,
            pady=5,
        )
        self.btn_proximo.pack(side="left", padx=15)

        self.btn_mensagens = tk.Button(
            frame_botoes,
            text="Motivos por que te amo 💌",
            command=self.mostrar_motivos,
            bg="#ffd1e8",
            fg="#333333",
            activebackground="#ffe0f0",
            activeforeground="#333333",
            font=("Arial", 10),
            relief="flat",
            padx=10,
            pady=5,
        )
        self.btn_mensagens.pack(side="right", padx=15)

        # Cenas da historinha
        self.cenas = self.criar_cenas()
        self.indice_cena = 0

        # Começa com primeira cena
        self.mostrar_texto(self.cenas[self.indice_cena])

        # Corações animados
        self.coracoes = []
        self.spawn_hearts()
        self.animar_hearts()

        # Pequena animação de “aproximar” os dois no final
        self.final_reached = False

    def criar_cenas(self):
        # Você pode editar os textos aqui para ficar mais a cara de vocês :)
        cenas = [
            f"Um dia, em meio a tantos caminhos, {SEU_NOME} teve a sorte de cruzar o caminho de "
            f"{NOME_NAMORADA}. Foi aí que começou uma das aventuras mais especiais da vida dele. 💫",

            f"{NOME_NAMORADA} não fazia ideia, mas cada conversa, cada risada e cada momento junto "
            f"ia virando um pedacinho de história que {SEU_NOME} nunca mais ia querer esquecer. ✨",

            f"Não era sobre um mundo de dragões ou magias, mas sim sobre algo muito mais raro: "
            f"o jeito único que {NOME_NAMORADA} faz tudo ficar mais leve, mais bonito e mais feliz. 💖",

            f"A cada dia, {SEU_NOME} percebia que, se essa vida fosse mesmo um jogo, "
            f"{NOME_NAMORADA} com certeza seria o maior prêmio que ele poderia desbloquear. 🏆",

            f"Talvez não tenha espadas, poções ou armaduras lendárias... "
            f"mas tem uma coisa bem melhor: um coração que escolheu, todos os dias, "
            f"cuidar de {NOME_NAMORADA} com carinho, respeito e muito amor. ❤️",

            (
                "E assim, essa aventura continua. Não tem ‘game over’, não tem fase final. "
                "Tem planos, sonhos, momentos e um pedido silencioso: "
                f'"{NOME_NAMORADA}, bora jogar esse jogo da vida juntinho por muito tempo?" 🥹💕'
            ),
        ]
        return cenas

    def mostrar_texto(self, texto):
        self.texto_historia.config(state="normal")
        self.texto_historia.delete("1.0", "end")
        self.texto_historia.insert("1.0", texto)
        self.texto_historia.config(state="disabled")

    def proximo_capitulo(self):
        if self.indice_cena < len(self.cenas) - 1:
            self.indice_cena += 1
            self.mostrar_texto(self.cenas[self.indice_cena])

            # Quando chegar nas últimas cenas, faz animaçãozinha dos personagens se aproximando
            if self.indice_cena == len(self.cenas) - 1 and not self.final_reached:
                self.final_reached = True
                self.animar_aproximacao(0)
        else:
            # Já está na última cena – você pode colocar algo extra aqui se quiser
            self.mostrar_texto(
                f"Independente da fase, do dia ou do momento...\n\n"
                f"Eu escolho você, {NOME_NAMORADA}. Sempre. 💘"
            )

    def mostrar_motivos(self):
        # Janela extra com “buff de autoestima” pra ela :)
        motivos = [
            "• Seu sorriso muda meu dia inteiro. 😌",
            "• Seu jeito de falar e brincar é único, e eu sou viciado nisso.",
            "• Eu amo quando você ri de verdade, daquele jeito que enche o ambiente.",
            "• Eu admiro demais a pessoa incrível que você é, por dentro e por fora.",
            "• Sou muito grato por ter você na minha vida. 💖",
        ]

        win = tk.Toplevel(self)
        win.title("Motivos por que te amo 💌")
        win.resizable(False, False)
        win.configure(bg="#fff0f6")

        tk.Label(
            win,
            text=f"Alguns motivos por que eu amo você, {NOME_NAMORADA}:",
            font=("Arial", 11, "bold"),
            bg="#fff0f6",
            fg="#333333",
            wraplength=360,
            justify="left",
        ).pack(padx=10, pady=(10, 5))

        texto = tk.Text(
            win,
            width=50,
            height=8,
            wrap="word",
            bg="#ffe6f2",
            fg="#333333",
            font=("Arial", 10),
            bd=0,
            padx=8,
            pady=8,
        )
        texto.pack(padx=10, pady=5)
        texto.insert("1.0", "\n".join(motivos))
        texto.config(state="disabled")

        tk.Button(
            win,
            text="Fechar 💗",
            command=win.destroy,
            bg="#ff6fa3",
            fg="white",
            activebackground="#ff8db8",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=5,
        ).pack(pady=(0, 10))

    # ---------------- Corações animados ---------------- #

    def spawn_hearts(self):
        # Cria um coração (texto) em posição aleatória na parte de baixo
        x = random.randint(30, 690)
        y = random.randint(230, 260)
        heart = self.canvas.create_text(
            x,
            y,
            text="❤",
            fill=random.choice(["#ff6fa3", "#ffb6c1", "#ffc0cb", "#ff85a2"]),
            font=("Arial", random.randint(12, 18), "bold"),
        )
        self.coracoes.append(heart)

        # Spawna um coração novo a cada 500–900 ms
        delay = random.randint(500, 900)
        self.after(delay, self.spawn_hearts)

    def animar_hearts(self):
        # Move os corações pra cima e apaga os que saírem da tela
        for heart in list(self.coracoes):
            self.canvas.move(heart, 0, -1.5)
            x, y = self.canvas.coords(heart)
            if y < -10:
                self.canvas.delete(heart)
                self.coracoes.remove(heart)

        self.after(30, self.animar_hearts)

    # ---------------- Aproximar os personagens ---------------- #

    def animar_aproximacao(self, passo):
        if passo < 25:
            # Move “você” pra direita e ela pra esquerda
            self.canvas.move(self.player, 4, 0)
            self.canvas.move(self.girlfriend, -4, 0)
            self.after(40, self.animar_aproximacao, passo + 1)
        else:
            # Depois de se aproximarem, mostra uma mensagem curtinha
            self.mostrar_texto(
                f"{SEU_NOME} e {NOME_NAMORADA} agora estão lado a lado.\n\n"
                f"Que essa aventura só fique mais bonita daqui pra frente. 💞"
            )


if __name__ == "__main__":
    app = LoveRPGApp()
    app.mainloop()
