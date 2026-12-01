
import tkinter as tk
from tkinter import messagebox, ttk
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

    # Verificar campos vazios
    if nome == "" or email == "" or telefone == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos antes de salvar!"
        )
        return

    # Salvar dados no banco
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
# FUNÇÃO PARA VISUALIZAR CLIENTES
# ==============================

def visualizar_clientes():

    # Criar uma nova janela
    janela_clientes = tk.Toplevel(janela)
    janela_clientes.title("Clientes Cadastrados")
    janela_clientes.geometry("650x350")
    janela_clientes.configure(bg="#f0e6ff")

    # Título da janela
    titulo_clientes = tk.Label(
        janela_clientes,
        text="Lista de Clientes Cadastrados",
        font=("Arial", 16, "bold"),
        bg="#f0e6ff",
        fg="#5b2c83"
    )
    titulo_clientes.pack(pady=15)

    # Criar tabela para exibir os clientes
    tabela = ttk.Treeview(
        janela_clientes,
        columns=("ID", "Nome", "Email", "Telefone"),
        show="headings"
    )

    # Configurar cabeçalhos
    tabela.heading("ID", text="ID")
    tabela.heading("Nome", text="Nome")
    tabela.heading("Email", text="E-mail")
    tabela.heading("Telefone", text="Telefone")

    # Configurar largura das colunas
    tabela.column("ID", width=50, anchor="center")
    tabela.column("Nome", width=170)
    tabela.column("Email", width=200)
    tabela.column("Telefone", width=150)

    tabela.pack(fill="both", expand=True, padx=15, pady=10)

    # Buscar os clientes no banco de dados
    cursor.execute("SELECT * FROM clientes ORDER BY id")
    clientes = cursor.fetchall()

    # Verificar se existem clientes cadastrados
    if len(clientes) == 0:
        messagebox.showinfo(
            "Informação",
            "Nenhum cliente cadastrado ainda.",
            parent=janela_clientes
        )
    else:
        # Inserir os dados na tabela
        for cliente in clientes:
            tabela.insert("", tk.END, values=cliente)


# ==============================
# INTERFACE GRÁFICA PRINCIPAL
# ==============================

janela = tk.Tk()
janela.title("Cadastro de Clientes")
janela.geometry("400x430")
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

entrada_nome = tk.Entry(
    janela,
    width=35,
    font=("Arial", 11)
)
entrada_nome.pack(pady=5)

# Campo E-mail
tk.Label(
    janela,
    text="E-mail:",
    font=("Arial", 11),
    bg="#f0e6ff"
).pack()

entrada_email = tk.Entry(
    janela,
    width=35,
    font=("Arial", 11)
)
entrada_email.pack(pady=5)

# Campo Telefone
tk.Label(
    janela,
    text="Telefone:",
    font=("Arial", 11),
    bg="#f0e6ff"
).pack()

entrada_telefone = tk.Entry(
    janela,
    width=35,
    font=("Arial", 11)
)
entrada_telefone.pack(pady=5)

# Botão Salvar
botao_salvar = tk.Button(
    janela,
    text="Salvar Cliente",
    command=salvar_cliente,
    bg="#7139a5",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22
)
botao_salvar.pack(pady=10)

# Botão Limpar
botao_limpar = tk.Button(
    janela,
    text="Limpar Formulário",
    command=limpar_formulario,
    bg="#999999",
    fg="white",
    font=("Arial", 10),
    width=22
)
botao_limpar.pack(pady=5)

# Botão Visualizar Clientes
botao_visualizar = tk.Button(
    janela,
    text="Visualizar Clientes",
    command=visualizar_clientes,
    bg="#5b2c83",
    fg="white",
    font=("Arial", 11, "bold"),
    width=22
)
botao_visualizar.pack(pady=10)


# ==============================
# INICIAR PROGRAMA
# ==============================

janela.mainloop()

# Fechar conexão com o banco
conexao.close()
