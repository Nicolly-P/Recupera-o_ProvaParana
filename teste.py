import tkinter as tk
from tkinter import messagebox

def aplicar_cor():
    cor = cor_escolhida.get()

    cores = {
        "Vermelho": "#ff6b6b",
        "Azul": "#6ba8ff",
        "Verde": "#6bff95",
        "Amarelo": "#fff56b",
        "Roxo": "#c06bff",
        "Rosa": "#ff9ee8"
    }

    if cor in cores:
        janela.config(bg=cores[cor])
        titulo.config(bg=cores[cor])
        mensagem.config(
            text=f"Sua cor favorita é {cor}!",
            bg=cores[cor]
        )
    else:
        messagebox.showwarning(
            "Aviso",
            "Selecione uma cor!"
        )

janela = tk.Tk()
janela.title("Personalizador de Cores")
janela.geometry("400x300")
janela.config(bg="white")

titulo = tk.Label(
    janela,
    text="Escolha sua cor favorita",
    font=("Arial", 16, "bold"),
    bg="white"
)
titulo.pack(pady=15)

cor_escolhida = tk.StringVar()

opcoes = [
    "Vermelho",
    "Azul",
    "Verde",
    "Amarelo",
    "Roxo",
    "Rosa"
]

menu = tk.OptionMenu(
    janela,
    cor_escolhida,
    *opcoes
)
menu.pack(pady=10)

botao = tk.Button(
    janela,
    text="Aplicar Cor",
    command=aplicar_cor,
    font=("Arial", 11)
)
botao.pack(pady=15)

mensagem = tk.Label(
    janela,
    text="A tela será personalizada!",
    font=("Arial", 12),
    bg="white"
)
mensagem.pack(pady=20)

janela.mainloop()