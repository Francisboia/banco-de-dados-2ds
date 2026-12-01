
import tkinter as tk
from tkinter import messagebox
import sqlite3

# ==============================
# CONEXÃO COM O BANCO DE DADOS
# ==============================

conexao = sqlite3.connect("clientes.db")
cursor = conexao.cursor()

# Criar tabela de clientes
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL,
    telefone TEXT NOT NULL
)
""")

conexao.commit()


# ==============================
# FUNÇÃO PARA SALVAR CLIENTE
# ==============================

def salvar_cliente():
    nome = entrada_nome.get()
    email = entrada_email.get()
    telefone = entrada_telefone.get()

    # Verificar se todos os campos foram preenchidos
    if nome == "" or email == "" or telefone == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos antes de salvar!"
        )
        return

    # Inserir os dados no banco
    cursor.execute("""
        INSERT INTO clientes (nome, email, telefone)
        VALUES (?, ?, ?)
    """, (nome, email, telefone))

    conexao.commit()

    messagebox.showinfo(
        "Sucesso",
        "Cliente cadastrado com sucesso!"
    )

    limpar_formulario()


# ==============================
# FUNÇÃO PARA LIMPAR FORMULÁRIO
# ==============================

def limpar_formulario():
    entrada_nome.delete(0, tk.END)
    entrada_email.delete(0, tk.END)
    entrada_telefone.delete(0, tk.END)


# ==============================
# INTERFACE GRÁFICA
# ==============================

janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("400x350")
janela.resizable(False, False)
janela.configure(bg="#f0e6ff")

# Título
titulo = tk.Label(
    janela,
    text="Cadastro de Clientes",
    font=("Arial", 18, "bold"),
    bg="#f0e6ff",
    fg="#5b2c83"
)
titulo.pack(pady=20)

# Campo Nome
tk.Label(
    janela,
    text="Nome:",
    font=("Arial", 11),
    bg="#f0e6ff"
).pack()

entrada_nome = tk.Entry(janela, width=35, font=("Arial", 11))
entrada_nome.pack(pady=5)

# Campo E-mail
tk.Label(
    janela,
    text="E-mail:",
    font=("Arial", 11),
    bg="#f0e6ff"
).pack()

entrada_email = tk.Entry(janela, width=35, font=("Arial", 11))
entrada_email.pack(pady=5)

# Campo Telefone
tk.Label(
    janela,
    text="Telefone:",
    font=("Arial", 11),
    bg="#f0e6ff"
).pack()

entrada_telefone = tk.Entry(janela, width=35, font=("Arial", 11))
entrada_telefone.pack(pady=5)

# Botão Salvar
botao_salvar = tk.Button(
    janela,
    text="Salvar Cliente",
    command=salvar_cliente,
    bg="#7139a5",
    fg="white",
    font=("Arial", 11, "bold"),
    width=20
)
botao_salvar.pack(pady=12)

# Botão Limpar
botao_limpar = tk.Button(
    janela,
    text="Limpar Formulário",
    command=limpar_formulario,
    bg="#999999",
    fg="white",
    font=("Arial", 10),
    width=20
)
botao_limpar.pack(pady=5)

# Iniciar programa
janela.mainloop()

# Fechar conexão ao encerrar
conexao.close()
