import customtkinter as ctk
from tkinter import messagebox
from database.database import inserir_estudante


class JanelaEstudante(ctk.CTkToplevel):

    def __init__(self, parent):
        super().__init__(parent)

        self.title("Adicionar Estudante")
        self.geometry("500x600")

        self.criar_formulario()

    def criar_formulario(self):

        ctk.CTkLabel(self, text="Novo Estudante", font=("Arial", 22, "bold")).pack(pady=20)

        self.nome = ctk.CTkEntry(self, placeholder_text="Nome")
        self.nome.pack(pady=10)

        self.email = ctk.CTkEntry(self, placeholder_text="Email")
        self.email.pack(pady=10)

        self.telefone = ctk.CTkEntry(self, placeholder_text="Telefone")
        self.telefone.pack(pady=10)

        self.universidade = ctk.CTkEntry(self, placeholder_text="Universidade")
        self.universidade.pack(pady=10)

        self.curso = ctk.CTkEntry(self, placeholder_text="Curso")
        self.curso.pack(pady=10)

        self.media = ctk.CTkEntry(self, placeholder_text="Média")
        self.media.pack(pady=10)

        self.rendimento = ctk.CTkEntry(self, placeholder_text="Rendimento Familiar")
        self.rendimento.pack(pady=10)

        ctk.CTkButton(
            self,
            text="Guardar",
            command=self.guardar
        ).pack(pady=20)

    def guardar(self):

        try:
            inserir_estudante(
                self.nome.get(),
                self.email.get(),
                self.telefone.get(),
                self.universidade.get(),
                self.curso.get(),
                float(self.media.get()),
                float(self.rendimento.get())
            )
            self.master.atualizar_tabela()
            messagebox.showinfo("Sucesso", "Estudante guardado!")
            self.destroy()

        except Exception as e:
            messagebox.showerror("Erro", str(e))