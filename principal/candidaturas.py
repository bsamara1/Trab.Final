import customtkinter as ctk
from PIL import Image


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES - Gestão de Candidaturas")
        self.state("zoomed")
        self.configure(fg_color="#F4F6FB")

        self.build_ui()

    def build_ui(self):

        # ==================================================
        # CONTAINER PRINCIPAL
        # ==================================================
        container = ctk.CTkFrame(self, fg_color="#F4F6FB")
        container.pack(fill="both", expand=True)

        # ==================================================
        # SIDEBAR
        # ==================================================
        sidebar = ctk.CTkFrame(
            container,
            width=250,
            fg_color="#0B2A4A",
            corner_radius=0
        )
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # ==================================================
        # LOGO
        # ==================================================
        ctk.CTkLabel(
            sidebar,
            text="SIBES",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            sidebar,
            text="Sistema de Bolsas de Estudo",
            font=("Segoe UI", 11),
            text_color="#B8C7D9"
        ).pack()

        # ==================================================
        # ÍCONES
        # ==================================================
        home = ctk.CTkImage(Image.open("assets/casa.png"), size=(20, 20))
        estudantes = ctk.CTkImage(Image.open("assets/perfil.png"), size=(20, 20))
        bolsas = ctk.CTkImage(Image.open("assets/bolsa.png"), size=(20, 20))
        candidaturas = ctk.CTkImage(Image.open("assets/candidatura.png"), size=(20, 20))
        avaliacao = ctk.CTkImage(Image.open("assets/avaliacao.png"), size=(20, 20))
        relatorios = ctk.CTkImage(Image.open("assets/relatorio.png"), size=(20, 20))
        utilizadores = ctk.CTkImage(Image.open("assets/utilizadores.png"), size=(20, 20))
        definicoes = ctk.CTkImage(Image.open("assets/definicao.png"), size=(20, 20))
        sair = ctk.CTkImage(Image.open("assets/sair.png"), size=(20, 20))

        # ==================================================
        # MENU
        # ==================================================
        menu = [
            ("Painel Principal", home),
            ("Estudantes", estudantes),
            ("Bolsas", bolsas),
            ("Candidaturas", candidaturas),
            ("Avaliação (Prolog)", avaliacao),
            ("Relatórios", relatorios),
            ("Utilizadores", utilizadores),
            ("Definições", definicoes)
        ]

        menu_frame = ctk.CTkFrame(sidebar, fg_color="transparent")
        menu_frame.pack(fill="x", pady=30)

        for texto, icone in menu:

            cor = "#2563EB" if texto == "Candidaturas" else "transparent"

            ctk.CTkButton(
                menu_frame,
                text=texto,
                image=icone,
                compound="left",
                anchor="w",
                height=45,
                corner_radius=8,
                fg_color=cor,
                hover_color="#11457B",
                text_color="white"
            ).pack(fill="x", padx=15, pady=4)

        # ==================================================
        # BOTÃO SAIR
        # ==================================================
        ctk.CTkFrame(
            sidebar,
            height=1,
            fg_color="#35506E"
        ).pack(side="bottom", fill="x", padx=15, pady=(0, 10))

        ctk.CTkButton(
            sidebar,
            text="Terminar Sessão",
            image=sair,
            compound="left",
            anchor="w",
            fg_color="transparent",
            hover_color="#11457B",
            text_color="#FF6B6B",
            height=45
        ).pack(side="bottom", fill="x", padx=15, pady=15)

        # ==================================================
        # ÁREA PRINCIPAL
        # ==================================================
        main = ctk.CTkFrame(
            container,
            fg_color="transparent"
        )
        main.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # ==================================================
        # TOPO
        # ==================================================
        topbar = ctk.CTkFrame(
            main,
            fg_color="transparent"
        )
        topbar.pack(fill="x")

        titulo = ctk.CTkFrame(topbar, fg_color="transparent")
        titulo.pack(side="left")

        ctk.CTkLabel(
            titulo,
            text="Candidaturas",
            font=("Segoe UI", 28, "bold"),
            text_color="#0B2A4A"
        ).pack(anchor="w")

        ctk.CTkLabel(
            titulo,
            text="Consultar e gerir candidaturas submetidas.",
            text_color="gray"
        ).pack(anchor="w")

        # ==================================================
        # LINHA
        # ==================================================
        ctk.CTkFrame(
            main,
            height=1,
            fg_color="#D9DDE3"
        ).pack(fill="x", pady=20)

        # ==================================================
        # FILTROS
        # ==================================================
        filtros = ctk.CTkFrame(
            main,
            fg_color="transparent"
        )
        filtros.pack(fill="x", pady=(0, 15))

        estado = ctk.CTkComboBox(
            filtros,
            values=[
                "Todos os estados",
                "Pendente",
                "Aprovada",
                "Rejeitada"
            ],
            width=250,
            height=42
        )
        estado.pack(side="left")
        estado.set("Todos os estados")

        bolsa = ctk.CTkComboBox(
            filtros,
            values=[
                "Todas as bolsas",
                "Bolsa de Mérito",
                "Bolsa Social",
                "Bolsa Desporto",
                "Bolsa Excelência",
                "Bolsa Inclusão"
            ],
            width=250,
            height=42
        )
        bolsa.pack(side="left", padx=15)
        bolsa.set("Todas as bolsas")

        pesquisa = ctk.CTkEntry(
            filtros,
            placeholder_text="Pesquisar estudante...",
            height=42
        )
        pesquisa.pack(side="left", fill="x", expand=True)

        # ==================================================
        # TABELA
        # ==================================================
        tabela = ctk.CTkFrame(
            main,
            fg_color="white",
            corner_radius=10
        )
        tabela.pack(fill="both", expand=True)

        # ==================================================
        # CABEÇALHO
        # ==================================================
        headers = [
            "ID",
            "Estudante",
            "Bolsa",
            "Data",
            "Estado",
            "Ações"
        ]

        larguras = [80, 250, 320, 220, 220, 120]

        header = ctk.CTkFrame(
            tabela,
            fg_color="#F8FAFC",
            height=55,
            corner_radius=0
        )
        header.pack(fill="x")

        for texto, largura in zip(headers, larguras):

            ctk.CTkLabel(
                header,
                text=texto,
                width=largura,
                font=("Segoe UI", 12, "bold"),
                text_color="#334155"
            ).pack(side="left", padx=5, pady=15)

        # ==================================================
        # DADOS
        # ==================================================
        candidaturas_dados = [
            [1, "João Silva", "Bolsa de Mérito", "20/05/2024", "Pendente"],
            [2, "Ana Santos", "Bolsa Social", "19/05/2024", "Aprovada"],
            [3, "Carlos Lima", "Bolsa Desporto", "18/05/2024", "Pendente"],
            [4, "Maria Costa", "Bolsa Excelência", "18/05/2024", "Rejeitada"],
            [5, "Pedro Borges", "Bolsa Inclusão", "17/05/2024", "Pendente"]
        ]

        for candidatura in candidaturas_dados:

            row = ctk.CTkFrame(
                tabela,
                fg_color="white",
                height=65,
                corner_radius=0
            )
            row.pack(fill="x")

            for valor, largura in zip(candidatura[:4], larguras[:4]):

                ctk.CTkLabel(
                    row,
                    text=str(valor),
                    width=largura,
                    anchor="w",
                    text_color="#334155",
                    font=("Segoe UI", 12)
                ).pack(side="left", padx=5)

            estado_txt = candidatura[4]

            if estado_txt == "Aprovada":
                bg = "#DCFCE7"
                fg = "#16A34A"

            elif estado_txt == "Rejeitada":
                bg = "#FEE2E2"
                fg = "#DC2626"

            else:
                bg = "#FEF3C7"
                fg = "#D97706"

            estado_frame = ctk.CTkFrame(
                row,
                fg_color="transparent",
                width=220
            )
            estado_frame.pack(side="left")

            ctk.CTkLabel(
                estado_frame,
                text=estado_txt,
                fg_color=bg,
                text_color=fg,
                corner_radius=15,
                width=100,
                height=30
            ).pack(pady=15)

            acao = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )
            acao.pack(side="left")

            ctk.CTkButton(
                acao,
                text="👁",
                width=35,
                height=35,
                fg_color="#EFF6FF",
                hover_color="#DBEAFE",
                text_color="#2563EB"
            ).pack(padx=5)

            ctk.CTkFrame(
                tabela,
                height=1,
                fg_color="#E5E7EB"
            ).pack(fill="x")

        # ==================================================
        # PAGINAÇÃO
        # ==================================================
        footer = ctk.CTkFrame(
            main,
            fg_color="transparent"
        )
        footer.pack(fill="x", pady=15)

        ctk.CTkLabel(
            footer,
            text="Mostrando 1 a 5 de 85 candidaturas",
            text_color="#334155",
            font=("Segoe UI", 12)
        ).pack(side="left")

        paginas = ctk.CTkFrame(
            footer,
            fg_color="transparent"
        )
        paginas.pack(side="right")

        for pagina in ["1", "2", "3", "...", "17"]:

            ctk.CTkButton(
                paginas,
                text=pagina,
                width=40,
                height=40,
                fg_color="white",
                text_color="#334155",
                border_width=1,
                border_color="#D1D5DB"
            ).pack(side="left", padx=4)


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = App()
    app.mainloop()