import customtkinter as ctk
from PIL import Image


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES - Gestão de Bolsas")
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

            cor = "#2563EB" if texto == "Bolsas" else "transparent"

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
            text="Bolsas",
            font=("Segoe UI", 28, "bold"),
            text_color="#0B2A4A"
        ).pack(anchor="w")

        ctk.CTkLabel(
            titulo,
            text="Gerir bolsas de estudo disponíveis.",
            text_color="gray"
        ).pack(anchor="w")

        btn_add = ctk.CTkButton(
            topbar,
            text="+ Adicionar Bolsa",
            width=180,
            height=42,
            fg_color="#2563EB",
            hover_color="#1D4ED8"
        )
        btn_add.pack(side="right")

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

        tipo = ctk.CTkComboBox(
            filtros,
            values=[
                "Todos os tipos",
                "Académica",
                "Social",
                "Desportiva",
                "Especial"
            ],
            width=220
        )
        tipo.pack(side="left")
        tipo.set("Todos os tipos")

        pesquisa = ctk.CTkEntry(
            filtros,
            placeholder_text="Pesquisar bolsa...",
            height=40
        )
        pesquisa.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(15, 0)
        )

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
            "Nome da Bolsa",
            "Tipo",
            "Valor",
            "Vagas",
            "Estado",
            "Ações"
        ]

        larguras = [60, 260, 180, 140, 120, 150, 120]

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
        # DADOS DAS BOLSAS
        # ==================================================
        bolsas_dados = [
            [1, "Bolsa de Mérito", "Académica", "50.000$", 50, "Ativa"],
            [2, "Bolsa Social", "Social", "40.000$", 80, "Ativa"],
            [3, "Bolsa Excelência", "Académica", "70.000$", 20, "Ativa"],
            [4, "Bolsa Desporto", "Desportiva", "35.000$", 30, "Encerrada"],
            [5, "Bolsa Inclusão", "Especial", "45.000$", 15, "Ativa"]
        ]

        for bolsa in bolsas_dados:

            row = ctk.CTkFrame(
                tabela,
                fg_color="white",
                height=65,
                corner_radius=0
            )
            row.pack(fill="x")

            for valor, largura in zip(bolsa[:5], larguras[:5]):

                ctk.CTkLabel(
                    row,
                    text=str(valor),
                    width=largura,
                    anchor="w",
                    text_color="#334155",
                    font=("Segoe UI", 12)
                ).pack(side="left", padx=5)

            estado_txt = bolsa[5]

            if estado_txt == "Ativa":
                bg = "#DCFCE7"
                fg = "#16A34A"
            else:
                bg = "#FEE2E2"
                fg = "#DC2626"

            estado_frame = ctk.CTkFrame(
                row,
                fg_color="transparent",
                width=150
            )
            estado_frame.pack(side="left")

            ctk.CTkLabel(
                estado_frame,
                text=estado_txt,
                fg_color=bg,
                text_color=fg,
                corner_radius=15,
                width=90,
                height=30
            ).pack(pady=15)

            acao = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )
            acao.pack(side="left")

            ctk.CTkButton(
                acao,
                text="✏",
                width=35,
                height=35,
                fg_color="#EFF6FF",
                hover_color="#DBEAFE",
                text_color="#2563EB"
            ).pack(side="left", padx=5)

            ctk.CTkButton(
                acao,
                text="🗑",
                width=35,
                height=35,
                fg_color="#FEF2F2",
                hover_color="#FEE2E2",
                text_color="#DC2626"
            ).pack(side="left", padx=5)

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
            text="Mostrando 1 a 5 de 25 bolsas",
            text_color="#334155",
            font=("Segoe UI", 12)
        ).pack(side="left")

        paginas = ctk.CTkFrame(
            footer,
            fg_color="transparent"
        )
        paginas.pack(side="right")

        for pagina in ["1", "2", "3", "...", "5"]:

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