import tkinter as tk
from tkinter import messagebox

class HanoiElegante:
    def __init__(self, root):
        self.root = root
        self.root.title("Torre de Hanói")
        self.root.geometry("450x600")
        self.root.configure(bg="#2c3e50")  # Cor de fundo azul escuro/cinza

        # --- Estilo de Fontes ---
        self.fonte_titulo = ("Segoe UI", 16, "bold")
        self.fonte_texto = ("Segoe UI", 10)
        self.fonte_console = ("Consolas", 10)

        # --- Cabeçalho ---
        self.header = tk.Frame(root, bg="#34495e", height=100)
        self.header.pack(fill="x", padx=0, pady=0)

        self.lbl_titulo = tk.Label(self.header, text="RESOLVEDOR DE HANÓI", 
                                   fg="#ecf0f1", bg="#34495e", font=self.fonte_titulo)
        self.lbl_titulo.pack(pady=20)

        # --- Área de Entrada ---
        self.frame_input = tk.Frame(root, bg="#2c3e50")
        self.frame_input.pack(pady=20)

        tk.Label(self.frame_input, text="Número de discos:", fg="#bdc3c7", 
                 bg="#2c3e50", font=self.fonte_texto).grid(row=0, column=0, padx=10)

        self.entry_discos = tk.Entry(self.frame_input, width=5, font=self.fonte_texto, 
                                     justify="center", relief="flat")
        self.entry_discos.insert(0, "3")
        self.entry_discos.grid(row=0, column=1, padx=10)

        # Botão estilizado manualmente
        self.btn_resolver = tk.Button(root, text="RESOLVER AGORA", command=self.iniciar_hanoi,
                                      bg="#27ae60", fg="white", font=("Segoe UI", 10, "bold"),
                                      relief="flat", cursor="hand2", padx=20, pady=5)
        self.btn_resolver.pack(pady=10)

        # --- Lista de Resultados ---
        self.frame_lista = tk.Frame(root, bg="#2c3e50")
        self.frame_lista.pack(expand=True, fill="both", padx=30, pady=20)

        self.scrollbar = tk.Scrollbar(self.frame_lista)
        self.scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(self.frame_lista, bg="#ecf0f1", fg="#2c3e50", 
                                  font=self.fonte_console, relief="flat", 
                                  yscrollcommand=self.scrollbar.set, borderwidth=10)
        self.listbox.pack(side="left", expand=True, fill="both")
        self.scrollbar.config(command=self.listbox.yview)

        # --- Rodapé ---
        self.status_var = tk.StringVar(value="Pronto para começar")
        self.lbl_status = tk.Label(root, textvariable=self.status_var, bg="#2c3e50", 
                                   fg="#95a5a6", font=("Segoe UI", 9, "italic"))
        self.lbl_status.pack(pady=10)

    def iniciar_hanoi(self):
        self.listbox.delete(0, tk.END)
        try:
            n = int(self.entry_discos.get())
            if n <= 0: raise ValueError
            
            self.status_var.set("Calculando...")
            self.root.update() # Atualiza a janela
            
            movimentos = []
            self.resolver_recursivo(n, 'A', 'C', 'B', movimentos)
            
            for i, m in enumerate(movimentos, 1):
                self.listbox.insert(tk.END, f" {i:02d} | {m}")
            
            self.status_var.set(f"Concluído! {len(movimentos)} movimentos.")
            
        except ValueError:
            messagebox.showerror("Erro", "Por favor, digite um número inteiro positivo.")

    def resolver_recursivo(self, n, origem, destino, auxiliar, lista):
        if n == 1:
            lista.append(f"Disco 1: {origem} ➔ {destino}")
            return
        self.resolver_recursivo(n - 1, origem, auxiliar, destino, lista)
        lista.append(f"Disco {n}: {origem} ➔ {destino}")
        self.resolver_recursivo(n - 1, auxiliar, destino, origem, lista)

if __name__ == "__main__":
    root = tk.Tk()
    app = HanoiElegante(root)
    root.mainloop()
