import customtkinter as ctk
from tkinter import messagebox


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("SIBES - Painel Principal")
        self.state("zoomed")

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)

        self.sidebar()
        self.frames()

        self.show_frame("dashboard")

    # ==================================================
    # SIDEBAR
    # ==================================================
    def sidebar(self):

        self.menu = ctk.CTkFrame(self.container, width=200, fg_color="#081A3C")
        self.menu.pack(side="left", fill="y")
        self.menu.pack_propagate(False)

        ctk.CTkButton(self.menu, text="Painel Principal",
                      command=lambda: self.show_frame("dashboard")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Estudantes",
                      command=lambda: self.show_frame("estudantes")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Bolsas",
                      command=lambda: self.show_frame("bolsas")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Candidaturas",
                      command=lambda: self.show_frame("candidaturas")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Avaliação",
                      command=lambda: self.show_frame("avaliacao")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Relatórios",
                      command=lambda: self.show_frame("relatorios")).pack(pady=10)

        ctk.CTkButton(self.menu, text="Perfil",
                      command=lambda: self.show_frame("perfil")).pack(pady=10)

    # ==================================================
    # FRAMES
    # ==================================================
    def frames(self):

        self.frames_dict = {}

        self.frames_dict["dashboard"] = self.dashboard_frame()
        self.frames_dict["estudantes"] = self.estudantes_frame()
        self.frames_dict["bolsas"] = self.bolsas_frame()
        self.frames_dict["candidaturas"] = self.candidaturas_frame()
        self.frames_dict["avaliacao"] = self.avaliacao_frame()
        self.frames_dict["relatorios"] = self.relatorios_frame()
        self.frames_dict["perfil"] = self.perfil_frame()

        for f in self.frames_dict.values():
            f.place(relx=0.2, rely=0, relwidth=0.8, relheight=1)

    # ==================================================
    # TROCA DE PÁGINA
    # ==================================================
    def show_frame(self, name):

        frame = self.frames_dict[name]
        frame.tkraise()

    # ==================================================
    # 2. PAINEL PRINCIPAL
    # ==================================================
    def dashboard_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Painel Principal",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        ctk.CTkLabel(frame, text="Bem-vindo Administrador").pack()

        return frame

    # ==================================================
    # 3. ESTUDANTES
    # ==================================================
    def estudantes_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Gestão de Estudantes",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        ctk.CTkButton(frame, text="+ Adicionar Estudante",
                      command=lambda: messagebox.showinfo("Info", "Adicionar estudante")).pack()

        return frame

    # ==================================================
    # 4. BOLSAS
    # ==================================================
    def bolsas_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Gestão de Bolsas",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        return frame

    # ==================================================
    # 5. CANDIDATURAS
    # ==================================================
    def candidaturas_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Gestão de Candidaturas",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        return frame

    # ==================================================
    # 6. AVALIAÇÃO
    # ==================================================
    def avaliacao_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Avaliação Inteligente",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        return frame

    # ==================================================
    # 7. RELATÓRIOS
    # ==================================================
    def relatorios_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Relatórios e Estatísticas",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        return frame

    # ==================================================
    # 8. PERFIL
    # ==================================================
    def perfil_frame(self):

        frame = ctk.CTkFrame(self.container, fg_color="#F5F7FB")

        ctk.CTkLabel(frame, text="Perfil do Utilizador",
                     font=("Segoe UI", 28, "bold")).pack(pady=20)

        return frame


if __name__ == "__main__":

    app = App()
    app.mainloop()