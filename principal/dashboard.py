import customtkinter as ctk


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES")
        self.state("zoomed")
        self.configure(fg_color="#F4F6FB")

        self.build_ui()

    def build_ui(self):

        # ==================================================
        # MAIN CONTAINER
        # ==================================================
        self.container = ctk.CTkFrame(self, fg_color="#F4F6FB")
        self.container.pack(fill="both", expand=True)

        # ==================================================
        # SIDEBAR
        # ==================================================
        self.sidebar = ctk.CTkFrame(self.container, width=240, fg_color="#0B2A4A")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="SIBES",
            font=("Segoe UI", 22, "bold"),
            text_color="white"
        ).pack(pady=30)

        menu = [
            "Painel Principal",
            "Estudantes",
            "Bolsas",
            "Candidaturas",
            "Avaliação (Prolog)",
            "Relatórios",
            "Utilizadores",
            "Definições"
        ]

        for item in menu:
            ctk.CTkButton(
                self.sidebar,
                text=item,
                fg_color="transparent",
                text_color="white",
                anchor="w",
                hover_color="#133A63"
            ).pack(fill="x", padx=15, pady=5)

        ctk.CTkButton(
            self.sidebar,
            text="Terminar Sessão",
            fg_color="transparent",
            text_color="#FF6B6B",
            hover_color="#2A3F5F"
        ).pack(side="bottom", pady=20, padx=15)

        # ==================================================
        # MAIN AREA
        # ==================================================
        self.main = ctk.CTkFrame(self.container, fg_color="transparent")
        self.main.pack(side="left", fill="both", expand=True, padx=20, pady=20)

        # TOP BAR
        topbar = ctk.CTkFrame(self.main, fg_color="white", corner_radius=12, height=60)
        topbar.pack(fill="x")

        ctk.CTkLabel(
            topbar,
            text="Painel Principal",
            font=("Segoe UI", 20, "bold"),
            text_color="#0B2A4A"
        ).pack(side="left", padx=20)

        user = ctk.CTkLabel(
            topbar,
            text="Administrador  🔔",
            text_color="#0B2A4A"
        )
        user.pack(side="right", padx=20)

        # ==================================================
        # WELCOME
        # ==================================================
        ctk.CTkLabel(
            self.main,
            text="Bem-vindo, Administrador! 👋",
            font=("Segoe UI", 22, "bold"),
            text_color="#0B2A4A"
        ).pack(anchor="w", pady=(20, 5))

        ctk.CTkLabel(
            self.main,
            text="Aqui está um resumo geral do sistema.",
            text_color="gray"
        ).pack(anchor="w")

        # ==================================================
        # CARDS
        # ==================================================
        cards_frame = ctk.CTkFrame(self.main, fg_color="transparent")
        cards_frame.pack(fill="x", pady=20)

        def card(title, value, color):
            frame = ctk.CTkFrame(cards_frame, fg_color=color, corner_radius=15, width=200, height=100)
            frame.pack(side="left", expand=True, padx=10)
            frame.pack_propagate(False)

            ctk.CTkLabel(frame, text=value, font=("Segoe UI", 26, "bold")).pack(pady=(15, 0))
            ctk.CTkLabel(frame, text=title).pack()

        card("Estudantes Registados", "120", "#E8F1FF")
        card("Bolsas Disponíveis", "15", "#EAF7EA")
        card("Candidaturas Submetidas", "85", "#FFF3E5")
        card("Aprovados Este ano", "40", "#F2E8FF")

        # ==================================================
        # CONTENT (GRAPH + TABLE)
        # ==================================================
        content = ctk.CTkFrame(self.main, fg_color="transparent")
        content.pack(fill="both", expand=True)

        # LEFT (GRAPH)
        left = ctk.CTkFrame(content, fg_color="white", corner_radius=15)
        left.pack(side="left", fill="both", expand=True, padx=10)

        ctk.CTkLabel(
            left,
            text="Candidaturas por Estado",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=10)

        ctk.CTkLabel(left, text="(Gráfico aqui)").pack(expand=True)

        # RIGHT (TABLE)
        right = ctk.CTkFrame(content, fg_color="white", corner_radius=15)
        right.pack(side="left", fill="both", expand=True, padx=10)

        ctk.CTkLabel(
            right,
            text="Candidaturas Recentes",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=10)

        for i in range(5):
            ctk.CTkLabel(
                right,
                text=f"Aluno {i+1} - Bolsa de Mérito - Pendente",
                anchor="w"
            ).pack(fill="x", padx=10, pady=5)


# ==================================================
# RUN
# ==================================================
if __name__ == "__main__":
    app = App()
    app.mainloop()