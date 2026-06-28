import customtkinter as ctk
from PIL import Image
from tkinter import messagebox
import os


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES")
        self.state("zoomed")
        self.configure(fg_color="#F4F6FB")

        self.ui()

    # =========================
    # UI PRINCIPAL
    # =========================
    def ui(self):

        self.container = ctk.CTkFrame(
            self,
            fg_color="#F4F6FB"
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.sidebar_ui()
        self.main_ui()

    # =========================
    # CARREGAR IMAGEM
    # =========================
    def carregar(self, caminho, size):

        if os.path.exists(caminho):

            return ctk.CTkImage(
                Image.open(caminho),
                size=size
            )

        return None

    # =========================
    # SIDEBAR
    # =========================
    def sidebar_ui(self):

        self.sidebar = ctk.CTkFrame(
            self.container,
            width=240,
            fg_color="#0B2A4A"
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        logo = self.carregar(
            "assets/logo.png",
            (40, 40)
        )

        logo_frame = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        logo_frame.pack(
            pady=(25, 35),
            padx=20,
            fill="x"
        )

        ctk.CTkLabel(
            logo_frame,
            image=logo,
            text=""
        ).grid(
            row=0,
            column=0,
            rowspan=2,
            padx=10
        )

        ctk.CTkLabel(
            logo_frame,
            text="SIBES",
            font=("Segoe UI", 20, "bold"),
            text_color="white"
        ).grid(
            row=0,
            column=1,
            sticky="w"
        )

        ctk.CTkLabel(
            logo_frame,
            text="Sistema Inteligente de Bolsas Sustentáveis",
            font=("Segoe UI", 11),
            text_color="#D6E4F0"
        ).grid(
            row=1,
            column=1,
            sticky="w"
        )

        # ÍCONES
        def icon(nome):
            return self.carregar(
                f"assets/{nome}",
                (20, 20)
            )

        self.logout = icon("sair.png")

        menu = [
            ("Painel Principal", icon("casa.png")),
            ("Estudantes", icon("perfil.png")),
            ("Bolsas", icon("bolsa.png")),
            ("Candidaturas", icon("candidatura.png")),
            ("Avaliação (Prolog)", icon("avaliacao.png")),
            ("Relatórios", icon("relatorio.png")),
            ("Utilizadores", icon("utilizadores.png")),
            ("Definições", icon("definicao.png"))
        ]

        for texto, icone in menu:

            ctk.CTkButton(
                self.sidebar,
                text=texto,
                image=icone,
                compound="left",
                fg_color="transparent",
                text_color="white",
                anchor="w",
                hover_color="#11457B",
                height=45
            ).pack(
                fill="x",
                padx=15,
                pady=5
            )

        
        ctk.CTkButton(
            self.sidebar,
            text="Terminar Sessão",
            image=self.logout,
            compound="left",
            anchor="w",
            fg_color="transparent",
            text_color="#FF6B6B",
            hover_color="#2A3F5F",
            height=45,
            command=self.terminar_sessao
        ).pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=20
        )
        ctk.CTkFrame(
            self.sidebar,
            height=1,
            fg_color="#35506E"
        ).pack(
            side="bottom",
            fill="x",
            padx=15,
            pady=(0, 10)
        )

    # =========================
    # TERMINAR
    # =========================
    def terminar_sessao(self):

        confirmar = messagebox.askyesno(
            "Terminar Sessão",
            "Deseja realmente terminar a sessão?"
        )

        if confirmar:
            self.destroy()

    # =========================
    # MAIN
    # =========================
   

    def main_ui(self):

        self.main = ctk.CTkFrame(
            self.container,
            fg_color="#F5F7FB"
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )
        self.main.pack_propagate(False)

        # =========================
        # TOPBAR
        # =========================

        top = ctk.CTkFrame(
            self.main,
            fg_color="#F5F7FB",
            height=80,
            corner_radius=0
        )

        top.pack(fill="x")
        top.pack_propagate(False)

        titulo = ctk.CTkFrame(
            top,
            fg_color="transparent"
        )

        titulo.pack(
            side="left",
            padx=30,
            pady=15
        )

        ctk.CTkLabel(
            titulo,
            text="Painel Principal",
            font=("Segoe UI", 24, "bold"),
            text_color="#142850"
        ).pack(anchor="w")

        # UTILIZADOR

        user = ctk.CTkFrame(
    top,
    fg_color="transparent"
)

        user.pack(
            side="right",
            padx=30
        )

        avatar = self.carregar(
            "assets/perfil.png",
            (40, 40)
        )

        seta = self.carregar(
            "assets/seta.png",
            (14, 14)
        )

        ctk.CTkLabel(
            user,
            image=avatar,
            text=""
        ).pack(side="left", padx=(0, 8))

        texto = ctk.CTkFrame(user, fg_color="transparent")
        texto.pack(side="left")

        ctk.CTkLabel(
            texto,
            text="Administrador",
            font=("Segoe UI", 14, "bold"),
            text_color="#162447"
        ).pack(anchor="w")

        ctk.CTkLabel(
            texto,
            text="admin@sibes.cv",
            font=("Segoe UI", 11),
            text_color="#7A7A7A"
        ).pack(anchor="w")

        ctk.CTkLabel(
            user,
            image=seta,
            text=""
        ).pack(side="left", padx=(8, 0))

        # LINHA

        ctk.CTkFrame(
            self.main,
            height=1,
            fg_color="#E4E8F0"
        ).pack(
            fill="x"
        )

        # =========================
        # TEXTO
        # =========================

        area = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        area.pack(
            fill="x",
            padx=35,
            pady=20
        )

        ctk.CTkLabel(
            area,
            text="Bem-vindo, Administrador! 👋",
            font=("Segoe UI", 28, "bold"),
            text_color="#162447"
        ).pack(anchor="w")

        ctk.CTkLabel(
            area,
            text="Aqui está um resumo geral do sistema.",
            text_color="#6B7280"
        ).pack(anchor="w")
        self.cards()

       
        # =========================
        # PAINÉIS
        # =========================

        baixo = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )

        baixo.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(10, 30)
        )

        baixo.grid_columnconfigure(0, weight=1)
        baixo.grid_columnconfigure(1, weight=1)

        # ESQUERDA

        box1 = ctk.CTkFrame(
            baixo,
            fg_color="white",
            corner_radius=12,
            border_width=1,
    border_color="#E5E7EB"
        )

        box1.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 10)
        )

        ctk.CTkLabel(
            box1,
            text="Candidaturas por Estado",
            font=("Segoe UI", 18, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        ctk.CTkLabel(
            box1,
            text="◉ Aprovadas   40 (47%)\n\n◉ Pendentes   25 (29%)\n\n◉ Rejeitadas   20 (24%)",
            justify="left"
        ).pack(
            padx=30,
            pady=60
        )

        # DIREITA

        box2 = ctk.CTkFrame(
        baixo,
        fg_color="white",
        corner_radius=12,
        border_width=1,
        border_color="#E5E7EB"
    )

        box2.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        ctk.CTkLabel(
            box2,
            text="Candidaturas Recentes",
            font=("Segoe UI", 18, "bold")
        ).pack(
            anchor="w",
            padx=20,
            pady=15
        )

        # HEADER tipo tabela
        header = ctk.CTkFrame(box2, fg_color="#F3F4F6")
        header.pack(fill="x", padx=20)

        ctk.CTkLabel(header, text="Nome", width=150, anchor="w").pack(side="left", padx=10, pady=8)
        ctk.CTkLabel(header, text="Bolsa", width=150, anchor="w").pack(side="left")
        ctk.CTkLabel(header, text="Estado", width=120, anchor="w").pack(side="right", padx=10)

        dados = [
            ["João Silva", "Bolsa Mérito", "Pendente"],
            ["Ana Santos", "Bolsa Social", "Aprovada"],
            ["Carlos Lima", "Bolsa Desporto", "Pendente"],
            ["Maria Costa", "Bolsa Excelência", "Rejeitada"]
        ]

        for nome, bolsa, estado in dados:

            linha = ctk.CTkFrame(box2, fg_color="transparent")
            linha.pack(fill="x", padx=20)

            ctk.CTkLabel(linha, text=nome, width=150, anchor="w").pack(side="left", padx=10, pady=8)
            ctk.CTkLabel(linha, text=bolsa, width=150, anchor="w").pack(side="left")
            ctk.CTkLabel(linha, text=estado, width=120, anchor="e").pack(side="right", padx=10)

            # linha horizontal estilo tabela
            ctk.CTkFrame(box2, height=1, fg_color="#E5E7EB").pack(fill="x", padx=20)

    def card(self, parent, col, title, subtitle, value, bg_color, circle_color, icon):

        c = ctk.CTkFrame(
            parent,
            corner_radius=16,
            fg_color=bg_color,
            height=120
        )

        c.grid(row=0, column=col, sticky="nsew", padx=10)
        c.grid_propagate(False)

        # =========================
        # LAYOUT PRINCIPAL (2 COLUNAS)
        # =========================
        c.grid_columnconfigure(0, weight=1)
        c.grid_columnconfigure(1, weight=3)

        # =========================
        # ÍCONE (ESQUERDA)
        # =========================
        icon_frame = ctk.CTkFrame(c, fg_color="transparent")
        icon_frame.grid(row=0, column=0, sticky="w", padx=15, pady=20)

        circulo = ctk.CTkFrame(
            icon_frame,
            width=45,
            height=45,
            corner_radius=22,
            fg_color=circle_color
        )
        circulo.pack()
        circulo.pack_propagate(False)

        img = self.carregar(icon, (22, 22))

        ctk.CTkLabel(
            circulo,
            image=img,
            text=""
        ).place(relx=0.5, rely=0.5, anchor="center")

        # =========================
        # TEXTO (DIREITA)
        # =========================
        text_frame = ctk.CTkFrame(c, fg_color="transparent")
        text_frame.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)

        # número (em cima à direita)
        ctk.CTkLabel(
            text_frame,
            text=value,
            font=("Segoe UI", 26, "bold"),
            text_color="#111827"
        ).pack(anchor="e")

        # texto (em baixo do número)
        ctk.CTkLabel(
            text_frame,
            text=title,
            font=("Segoe UI", 12, "bold"),
            text_color="#374151"
        ).pack(anchor="e")

        ctk.CTkLabel(
            text_frame,
            text=subtitle,
            font=("Segoe UI", 11),
            text_color="#6B7280"
        ).pack(anchor="e")
    def cards(self):

            frame = ctk.CTkFrame(
                self.main,
                fg_color="transparent"
            )

            frame.pack(
                fill="x",
                padx=35,
                pady=15
            )

            frame.grid_columnconfigure(
                (0, 1, 2, 3),
                weight=1
            )

            self.card(frame,0,
                    "Estudantes",
                    "Estudantes registrados",
                    "120",
                    "#EEF4FF",
                    "#C7D6FF",
                    "assets/chapeu.png")

            self.card(frame,1,
                    "Bolsas",
                    "Bolsas disponíveis",
                    "15",
                    "#ECFFF0",
                    "#BFEFCC",
                    "assets/livro.png")

            self.card(frame,2,
                    "Candidaturas",
                    "Candidaturas submetidas",
                    "85",
                    "#FFF8EA",
                    "#FFE2A8",
                    "assets/formulario.png")

            self.card(frame,3,
                    "Aprovados",
                    "Aprovados este mês",
                    "40",
                    "#F6EEFF",
                    "#D9C6FF",
                    "assets/certo.png")
                    
        # =========================
        # RUN
        # =========================


if __name__ == "__main__":

    app = App()
    app.mainloop()
