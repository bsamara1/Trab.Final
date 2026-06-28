import customtkinter as ctk
from PIL import Image
from database.database import conectar
from principal.janela_estudante import JanelaEstudante


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES")
        self.state("zoomed")
        self.configure(fg_color="#F4F6FB")

        self.build_ui()

    def build_ui(self):

        # ==================================================
        # CONTAINER PRINCIPAL
        # ==================================================
        self.container = ctk.CTkFrame(self, fg_color="#F4F6FB")
        self.container.pack(fill="both", expand=True)

        # ==================================================
        # SIDEBAR
        # ==================================================
        self.sidebar = ctk.CTkFrame(
            self.container,
            width=250,
            fg_color="#0B2A4A",
            corner_radius=0
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # ==================================================
        # LOGO
        # ==================================================
        ctk.CTkLabel(
            self.sidebar,
            text="SIBES",
            font=("Segoe UI", 26, "bold"),
            text_color="white"
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="Sistema de Bolsas de Estudo",
            font=("Segoe UI", 11),
            text_color="#B8C7D9"
        ).pack()

        # ==================================================
        # ÍCONES
        # ==================================================
        self.home = ctk.CTkImage(Image.open("assets/casa.png"), size=(20, 20))
        self.icon_students = ctk.CTkImage(Image.open("assets/perfil.png"), size=(20, 20))
        self.icon_scholarship = ctk.CTkImage(Image.open("assets/bolsa.png"), size=(20, 20))
        self.icon_applications = ctk.CTkImage(Image.open("assets/candidatura.png"), size=(20, 20))
        self.icon_prolog = ctk.CTkImage(Image.open("assets/avaliacao.png"), size=(20, 20))
        self.icon_reports = ctk.CTkImage(Image.open("assets/relatorio.png"), size=(20, 20))
        self.icon_users = ctk.CTkImage(Image.open("assets/utilizadores.png"), size=(20, 20))
        self.icon_settings = ctk.CTkImage(Image.open("assets/definicao.png"), size=(20, 20))
        self.terminar = ctk.CTkImage(Image.open("assets/sair.png"), size=(20, 20))

        # ==================================================
        # MENU
        # ==================================================
        menu_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        menu_frame.pack(fill="x", pady=30)

        menu = [
            ("Painel Principal", self.home),
            ("Estudantes", self.icon_students),
            ("Bolsas", self.icon_scholarship),
            ("Candidaturas", self.icon_applications),
            ("Avaliação (Prolog)", self.icon_prolog),
            ("Relatórios", self.icon_reports),
            ("Utilizadores", self.icon_users),
            ("Definições", self.icon_settings)
        ]

        for texto, icone in menu:

            cor = "#2563EB" if texto == "Estudantes" else "transparent"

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
        # RODAPÉ SIDEBAR
        # ==================================================
        

        ctk.CTkButton(
            self.sidebar,
            text="Terminar Sessão",
            image=self.terminar,
            compound="left",
            anchor="w",
            fg_color="transparent",
            hover_color="#11457B",
            text_color="#FF6B6B",
            height=45
        ).pack(side="bottom", fill="x", padx=15, pady=15)
        ctk.CTkFrame(
            self.sidebar,
            height=1,
            fg_color="#35506E"
        ).pack(side="bottom", fill="x", padx=15, pady=(0, 10))

        # ==================================================
        # ÁREA PRINCIPAL
        # ==================================================
        self.main = ctk.CTkFrame(
            self.container,
            fg_color="transparent"
        )
        self.main.pack(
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
            self.main,
            fg_color="transparent"
        )
        topbar.pack(fill="x")

        title_frame = ctk.CTkFrame(topbar, fg_color="transparent")
        title_frame.pack(side="left")

        ctk.CTkLabel(
            title_frame,
            text="Estudantes",
            font=("Segoe UI", 28, "bold"),
            text_color="#0B2A4A"
        ).pack(anchor="w")

        ctk.CTkLabel(
            title_frame,
            text="Gerir todos os estudantes registados.",
            text_color="#6B7280",
            font=("Segoe UI", 13)
        ).pack(anchor="w")

        add_btn = ctk.CTkButton(
            topbar,
            text="+ Adicionar Estudante",
            command=self.abrir_janela_estudante,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            width=200,
            height=42,
            corner_radius=8,
            font=("Segoe UI", 13, "bold")
        )
        add_btn.pack(side="right")

        # ==================================================
        # SEPARADOR
        # ==================================================
        ctk.CTkFrame(
            self.main,
            height=1,
            fg_color="#D1D5DB"
        ).pack(fill="x", pady=20)

        # ==================================================
        # PESQUISA E FILTRO
        # ==================================================
        filter_frame = ctk.CTkFrame(
            self.main,
            fg_color="transparent"
        )
        filter_frame.pack(fill="x", pady=(0, 15))

        search = ctk.CTkEntry(
            filter_frame,
            placeholder_text="Pesquisar por nome, email ou curso...",
            height=45,
            corner_radius=8
        )
        search.pack(side="left", fill="x", expand=True)

        combo = ctk.CTkComboBox(
            filter_frame,
            values=["Todos", "UniCV", "UniPiaget", "UniMindelo"],
            width=180,
            height=45
        )
        combo.pack(side="left", padx=(15, 0))
        combo.set("Todos")

        # ==================================================
        # TABELA
        # ==================================================
        self.table_card = ctk.CTkFrame(
            self.main,
            fg_color="white",
            corner_radius=10
        )
        self.table_card.pack(fill="both", expand=True)

        # ==================================================
        # CABEÇALHO
        # ==================================================
        headers = [
            "ID",
            "Nome",
            "Email",
            "Universidade",
            "Curso",
            "Média",
            "Rendimento",
            "Ações"
        ]

        widths = [50, 150, 220, 140, 180, 80, 120, 120]

        header = ctk.CTkFrame(
            table_card,
            fg_color="#F8FAFC",
            height=55,
            corner_radius=0
        )
        header.pack(fill="x")

        for texto, largura in zip(headers, widths):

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
        estudantes = self.carregar_estudantes()

        for estudante in estudantes:

            row = ctk.CTkFrame(
                table_card,
                fg_color="white",
                height=65,
                corner_radius=0
            )
            row.pack(fill="x")

            for valor, largura in zip(estudante, widths[:-1]):

                ctk.CTkLabel(
                    row,
                    text=str(valor),
                    width=largura,
                    anchor="w",
                    text_color="#334155",
                    font=("Segoe UI", 12)
                ).pack(side="left", padx=5)

            actions = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )
            actions.pack(side="left")

            ctk.CTkButton(
                actions,
                text="✎",
                width=35,
                height=35,
                fg_color="#EFF6FF",
                hover_color="#DBEAFE",
                text_color="#2563EB"
            ).pack(side="left", padx=5)

            ctk.CTkButton(
                actions,
                text="🗑",
                width=35,
                height=35,
                fg_color="#FEF2F2",
                hover_color="#FEE2E2",
                text_color="#EF4444"
            ).pack(side="left", padx=5)

            ctk.CTkFrame(
                table_card,
                height=1,
                fg_color="#E5E7EB"
            ).pack(fill="x")
    def abrir_janela_estudante(self):
        JanelaEstudante(self)
    def carregar_estudantes(self):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                id,
                nome,
                email,
                universidade,
                curso,
                media,
                rendimento
            FROM estudantes
            ORDER BY id
        """)

        dados = cursor.fetchall()

        conn.close()

        return dados
    
    def atualizar_tabela(self):

        for widget in self.table_card.winfo_children():
            widget.destroy()

        self.build_table()

    def build_table(self):

        estudantes = self.carregar_estudantes()

        headers = [
            "ID", "Nome", "Email", "Universidade",
            "Curso", "Média", "Rendimento", "Ações"
        ]

        widths = [50, 150, 220, 140, 180, 80, 120, 120]

        header = ctk.CTkFrame(self.table_card, fg_color="#F8FAFC")
        header.pack(fill="x")

        for texto, largura in zip(headers, widths):
            ctk.CTkLabel(
                header,
                text=texto,
                width=largura,
                font=("Segoe UI", 12, "bold"),
                text_color="#334155"
            ).pack(side="left", padx=5, pady=10)

        for estudante in estudantes:

            row = ctk.CTkFrame(self.table_card, fg_color="white")
            row.pack(fill="x")

            for valor, largura in zip(estudante, widths[:-1]):
                ctk.CTkLabel(
                    row,
                    text=str(valor),
                    width=largura,
                    anchor="w"
                ).pack(side="left", padx=5)

            actions = ctk.CTkFrame(row, fg_color="transparent")
            actions.pack(side="left")

            ctk.CTkButton(actions, text="✎", width=30).pack(side="left", padx=2)
            ctk.CTkButton(actions, text="🗑", width=30).pack(side="left", padx=2)
# ==================================================
# EXECUTAR
# ==================================================
if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")

    app = App()
    app.mainloop()