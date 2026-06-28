import os
import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class Dashboard(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES - Sistema Inteligente de Bolsas")
        self.state("zoomed")
        self.configure(fg_color="#EEF2F7")

        self.sidebar_width = 230

        self.criar_interface()

    # =====================================================
    # IMAGENS
    # =====================================================

    def carregar_imagem(self, caminho, tamanho):

        if os.path.exists(caminho):
            return ctk.CTkImage(
                Image.open(caminho),
                size=tamanho
            )

        return None

    # =====================================================
    # INTERFACE
    # =====================================================

    def criar_interface(self):

        self.container = ctk.CTkFrame(
            self,
            fg_color="#EEF2F7",
            corner_radius=0
        )

        self.container.pack(
            fill="both",
            expand=True
        )

        self.criar_sidebar()

        self.main = ctk.CTkFrame(
            self.container,
            fg_color="#EEF2F7",
            corner_radius=0
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0,20),
            pady=20
        )

        self.criar_topbar()
    def criar_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self.container,
            width=self.sidebar_width,
            fg_color="#082B4E",
            corner_radius=20
        )

        self.sidebar.pack(
            side="left",
            fill="y",
            padx=20,
            pady=20
        )

        self.sidebar.pack_propagate(False)
        
        logo = self.carregar_imagem(
            "assets/logo.png",
            (45,45)
        )

        topo = ctk.CTkFrame(
            self.sidebar,
            fg_color="transparent"
        )

        topo.pack(
            fill="x",
            pady=(25,40),
            padx=20
        )

        ctk.CTkLabel(
            topo,
            image=logo,
            text=""
        ).pack(side="left")

        textos = ctk.CTkFrame(
            topo,
            fg_color="transparent"
        )

        textos.pack(
            side="left",
            padx=10
        )

        ctk.CTkLabel(
            textos,
            text="SIBES",
            font=("Segoe UI",22,"bold"),
            text_color="white"
        ).pack(anchor="w")

        ctk.CTkLabel(
            textos,
            text="Sistema Inteligente",
            font=("Segoe UI",11),
            text_color="#BFD2E3"
        ).pack(anchor="w")
        itens = [

            ("Painel Principal","casa.png"),
            ("Estudantes","perfil.png"),
            ("Bolsas","bolsa.png"),
            ("Candidaturas","candidatura.png"),
            ("Avaliação (Prolog)","avaliacao.png"),
            ("Relatórios","relatorio.png"),
            ("Utilizadores","utilizadores.png"),
            ("Definições","definicao.png")

        ]
        for indice,(texto,icone) in enumerate(itens):

            imagem = self.carregar_imagem(
                f"assets/{icone}",
                (22,22)
            )

            ativo = indice == 0

            ctk.CTkButton(

                self.sidebar,

                text=texto,

                image=imagem,

                compound="left",

                anchor="w",

                height=48,

                corner_radius=10,

                font=("Segoe UI",14),

                fg_color="#2E6CF6" if ativo else "transparent",

                hover_color="#2558CC",

                text_color="white"

            ).pack(

                fill="x",

                padx=15,

                pady=4

            )
            ctk.CTkFrame(
            self.sidebar,
            fg_color="#24486E",
            height=1
        ).pack(
            side="bottom",
            fill="x",
            padx=20,
            pady=(0,15)
        )
        sair = self.carregar_imagem(
            "assets/sair.png",
            (20,20)
        )

        ctk.CTkButton(

            self.sidebar,

            text="Terminar Sessão",

            image=sair,

            compound="left",

            anchor="w",

            fg_color="transparent",

            hover_color="#143A63",

            text_color="#FF6B6B",

            font=("Segoe UI",14),

            height=45,

            command=self.destroy

        ).pack(

            side="bottom",

            fill="x",

            padx=15,

            pady=15

        )
# =====================================================
# TOPBAR
# =====================================================

    def criar_topbar(self):

    # PAINEL PRINCIPAL
        self.card_principal = ctk.CTkFrame(
            self.main,
            fg_color="white",
            corner_radius=18
        )
        self.card_principal.pack(
            fill="both",
            expand=True
        )

        # ==========================
        # BARRA SUPERIOR
        # ==========================

        top = ctk.CTkFrame(
            self.card_principal,
            fg_color="white",
            height=80,
            corner_radius=0
        )
        top.pack(fill="x")
        top.pack_propagate(False)

        # TÍTULO

        ctk.CTkLabel(
            top,
            text="Painel Principal",
            font=("Segoe UI", 30, "bold"),
            text_color="#162447"
        ).pack(
            side="left",
            padx=30
        )

    # ==========================
    # NOTIFICAÇÃO
    # ==========================

        sino = self.carregar_imagem(
            "assets/notificacao.png",
            (22,22)
        )

        ctk.CTkButton(
            top,
            text="",
            image=sino,
            width=40,
            fg_color="transparent",
            hover_color="#F4F6FB"
        ).pack(
            side="right",
            padx=(0,25)
        )

        # ==========================
        # UTILIZADOR
        # ==========================

        avatar = self.carregar_imagem(
            "assets/perfil.png",
            (42,42)
        )

        seta = self.carregar_imagem(
            "assets/seta.png",
            (14,14)
        )

        utilizador = ctk.CTkFrame(
            top,
            fg_color="transparent"
        )

        utilizador.pack(
            side="right",
            padx=20
        )

        ctk.CTkLabel(
            utilizador,
            image=avatar,
            text=""
        ).pack(
            side="left",
            padx=(0,10)
        )

        info = ctk.CTkFrame(
            utilizador,
            fg_color="transparent"
        )

        info.pack(side="left")

        ctk.CTkLabel(
            info,
            text="Administrador",
            font=("Segoe UI",14,"bold"),
            text_color="#162447"
        ).pack(anchor="w")

        ctk.CTkLabel(
            info,
            text="admin@sibes.cv",
            font=("Segoe UI",11),
            text_color="#6B7280"
        ).pack(anchor="w")

        ctk.CTkLabel(
            utilizador,
            image=seta,
            text=""
        ).pack(
            side="left",
            padx=10
        )

        # ==========================
        # LINHA
        # ==========================

        ctk.CTkFrame(
            self.card_principal,
            height=1,
            fg_color="#E6EAF2"
        ).pack(fill="x")

        # ==========================
        # BOAS-VINDAS
        # ==========================

        boas = ctk.CTkFrame(
            self.card_principal,
            fg_color="transparent"
        )

        boas.pack(
            fill="x",
            padx=35,
            pady=25
        )

        ctk.CTkLabel(
            boas,
            text="Bem-vindo, Administrador! 👋",
            font=("Segoe UI",28,"bold"),
            text_color="#162447"
        ).pack(anchor="w")

        ctk.CTkLabel(
            boas,
            text="Aqui está um resumo geral do sistema.",
            font=("Segoe UI",13),
            text_color="#7A8599"
        ).pack(anchor="w")

        # ==========================
        # CARDS
        # ==========================

        self.criar_cards()


# =====================================================
# CARDS
# =====================================================

    def criar_cards(self):

        frame = ctk.CTkFrame(
            self.card_principal,
            fg_color="transparent"
        )

        frame.pack(
            fill="x",
            padx=35,
            pady=(0,25)
        )

        for i in range(4):
            frame.grid_columnconfigure(i, weight=1)

        self.card(
            frame,
            0,
            "120",
            "Estudantes\nRegistados",
            "#EAF2FF",
            "assets/chapeu.png"
        )

        self.card(
            frame,
            1,
            "15",
            "Bolsas\nDisponíveis",
            "#ECFFF2",
            "assets/livro.png"
        )

        self.card(
            frame,
            2,
            "85",
            "Candidaturas\nSubmetidas",
            "#FFF7E6",
            "assets/formulario.png"
        )

        self.card(
            frame,
            3,
            "40",
            "Aprovados\nEste mês",
            "#F5EDFF",
            "assets/certo.png"
        )

        # Próxima secção do dashboard
        self.criar_paineis()
    # =====================================================
    # CARD
    # =====================================================

    def card(self, parent, coluna, numero, titulo, cor, icone):

        card = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3",
            height=130
        )

        card.grid(
            row=0,
            column=coluna,
            padx=8,
            sticky="nsew"
        )

        card.grid_propagate(False)

        topo = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        topo.pack(
            fill="x",
            padx=20,
            pady=(18,10)
        )

        circulo = ctk.CTkFrame(
            topo,
            width=52,
            height=52,
            corner_radius=26,
            fg_color=cor
        )

        circulo.pack(side="left")
        circulo.pack_propagate(False)

        imagem = self.carregar_imagem(
            icone,
            (24,24)
        )

        ctk.CTkLabel(
            circulo,
            image=imagem,
            text=""
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            topo,
            text=numero,
            font=("Segoe UI",28,"bold"),
            text_color="#162447"
        ).pack(
            side="right"
        )

        ctk.CTkLabel(
            card,
            text=titulo,
            justify="left",
            font=("Segoe UI",13),
            text_color="#70798B"
        ).pack(
            anchor="w",
            padx=20
        )


# =====================================================
# PAINÉIS INFERIORES
# =====================================================

    def criar_paineis(self):

        area = ctk.CTkFrame(
            self.card_principal,
            fg_color="transparent"
        )

        area.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0,30)
        )

        area.grid_columnconfigure(0, weight=1)
        area.grid_columnconfigure(1, weight=1)

        area.grid_rowconfigure(0, weight=1)

        # ============================================
        # PAINEL ESQUERDO
        # ============================================

        self.painel_grafico = ctk.CTkFrame(
            area,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3"
        )

        self.painel_grafico.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0,10)
        )

        ctk.CTkLabel(
            self.painel_grafico,
            text="Candidaturas por Estado",
            font=("Segoe UI",18,"bold"),
            text_color="#162447"
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        # O gráfico será criado na Parte 3B
        self.area_grafico = ctk.CTkFrame(
            self.painel_grafico,
            fg_color="white"
        )

        self.area_grafico.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        # ============================================
        # PAINEL DIREITO
        # ============================================

        self.painel_lista = ctk.CTkFrame(
            area,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3"
        )

        self.painel_lista.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        ctk.CTkLabel(
            self.painel_lista,
            text="Candidaturas Recentes",
            font=("Segoe UI",18,"bold"),
            text_color="#162447"
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        self.lista = ctk.CTkScrollableFrame(
            self.painel_lista,
            fg_color="transparent"
        )

        self.lista.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0,10)
        )

        self.dados = [

            ("João Silva","Bolsa Mérito","Pendente"),

            ("Ana Santos","Bolsa Social","Aprovada"),

            ("Carlos Lima","Bolsa Desporto","Pendente"),

            ("Maria Costa","Bolsa Excelência","Rejeitada"),

            ("Pedro Gomes","Bolsa Mérito","Aprovada"),

            ("Sara Lima","Bolsa Social","Pendente")

        ]

        # As linhas serão criadas na Parte 3B

        self.preencher_tabela()
# =====================================================
# CARD
# =====================================================

    def card(self, parent, coluna, numero, titulo, cor, icone):

        card = ctk.CTkFrame(
            parent,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3",
            height=130
        )

        card.grid(
            row=0,
            column=coluna,
            padx=8,
            sticky="nsew"
        )

        card.grid_propagate(False)

        topo = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        topo.pack(
            fill="x",
            padx=20,
            pady=(18,10)
        )

        circulo = ctk.CTkFrame(
            topo,
            width=52,
            height=52,
            corner_radius=26,
            fg_color=cor
        )

        circulo.pack(side="left")
        circulo.pack_propagate(False)

        imagem = self.carregar_imagem(
            icone,
            (24,24)
        )

        ctk.CTkLabel(
            circulo,
            image=imagem,
            text=""
        ).place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        ctk.CTkLabel(
            topo,
            text=numero,
            font=("Segoe UI",28,"bold"),
            text_color="#162447"
        ).pack(
            side="right"
        )

        ctk.CTkLabel(
            card,
            text=titulo,
            justify="left",
            font=("Segoe UI",13),
            text_color="#70798B"
        ).pack(
            anchor="w",
            padx=20
        )


    # =====================================================
    # PAINÉIS INFERIORES
    # =====================================================

    def criar_paineis(self):

        area = ctk.CTkFrame(
            self.card_principal,
            fg_color="transparent"
        )

        area.pack(
            fill="both",
            expand=True,
            padx=35,
            pady=(0,30)
        )

        area.grid_columnconfigure(0, weight=1)
        area.grid_columnconfigure(1, weight=1)

        area.grid_rowconfigure(0, weight=1)

        # ============================================
        # PAINEL ESQUERDO
        # ============================================

        self.painel_grafico = ctk.CTkFrame(
            area,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3"
        )

        self.painel_grafico.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0,10)
        )

        ctk.CTkLabel(
            self.painel_grafico,
            text="Candidaturas por Estado",
            font=("Segoe UI",18,"bold"),
            text_color="#162447"
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        # O gráfico será criado na Parte 3B
        self.area_grafico = ctk.CTkFrame(
            self.painel_grafico,
            fg_color="white"
        )

        self.area_grafico.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

    # ============================================
    # PAINEL DIREITO
    # ============================================

        self.painel_lista = ctk.CTkFrame(
            area,
            fg_color="white",
            corner_radius=15,
            border_width=1,
            border_color="#E8ECF3"
        )

        self.painel_lista.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        ctk.CTkLabel(
            self.painel_lista,
            text="Candidaturas Recentes",
            font=("Segoe UI",18,"bold"),
            text_color="#162447"
        ).pack(
            anchor="w",
            padx=20,
            pady=20
        )

        self.lista = ctk.CTkScrollableFrame(
            self.painel_lista,
            fg_color="transparent"
        )

        self.lista.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0,10)
        )

        self.dados = [

            ("João Silva","Bolsa Mérito","Pendente"),

            ("Ana Santos","Bolsa Social","Aprovada"),

            ("Carlos Lima","Bolsa Desporto","Pendente"),

            ("Maria Costa","Bolsa Excelência","Rejeitada"),

            ("Pedro Gomes","Bolsa Mérito","Aprovada"),

            ("Sara Lima","Bolsa Social","Pendente")

        ]

        # As linhas serão criadas na Parte 3B

        self.preencher_tabela()
# =====================================================
# RESPONSIVIDADE
# =====================================================

    def atualizar_dashboard(self):

        """
        Atualiza futuramente os indicadores do dashboard.
        Aqui poderão ser ligadas consultas ao banco de dados.
        """

        pass


    # =====================================================
    # ALTERAR UTILIZADOR
    # =====================================================

    def menu_utilizador(self):

        messagebox.showinfo(
            "Utilizador",
            "Menu do utilizador."
        )


    # =====================================================
    # ABRIR MÓDULOS
    # =====================================================

    def abrir_estudantes(self):
        print("Abrir módulo Estudantes")


    def abrir_bolsas(self):
        print("Abrir módulo Bolsas")


    def abrir_candidaturas(self):
        print("Abrir módulo Candidaturas")


    def abrir_relatorios(self):
        print("Abrir módulo Relatórios")


    def abrir_utilizadores(self):
        print("Abrir módulo Utilizadores")


    def abrir_definicoes(self):
        print("Abrir módulo Definições")


    # =====================================================
    # TERMINAR SESSÃO
    # =====================================================

    def terminar_sessao(self):

        resposta = messagebox.askyesno(
            "Terminar Sessão",
            "Deseja realmente terminar a sessão?"
        )

        if resposta:
            self.destroy()


    # =====================================================
    # TEMA
    # =====================================================

    def aplicar_estilo(self):

        self.configure(
            fg_color="#EEF2F7"
        )


    # =====================================================
    # FUTURAS ATUALIZAÇÕES
    # =====================================================

    def atualizar_estatisticas(self):

        """
        Futuramente:
            - Total de estudantes
            - Total de bolsas
            - Total de candidaturas
            - Aprovados
        """
        pass


    def atualizar_tabela(self):

        """
        Futuramente:
            Atualizar tabela através da base de dados.
        """
        pass


    def atualizar_grafico(self):

        """
        Futuramente:
            Atualizar gráfico automaticamente.
        """
        pass


    # =====================================================
    # EVENTOS
    # =====================================================

    def configurar_eventos(self):

        self.bind(
            "<F5>",
            lambda e: self.atualizar_dashboard()
        )


    # =====================================================
    # INICIALIZAÇÃO FINAL
    # =====================================================

    def iniciar(self):

        self.aplicar_estilo()

        self.configurar_eventos()

        self.atualizar_dashboard()


# =====================================================
# EXECUÇÃO
# =====================================================

if __name__ == "__main__":

    app = Dashboard()

    app.iniciar()

    app.mainloop()