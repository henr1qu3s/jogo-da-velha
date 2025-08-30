import tkinter as tk
from tkinter import messagebox  # janela de vitória

jogador = "X"

def verificar_vencedor():
    # Linhas
    for i in range(3):
        if botoes[i][0]["text"] == botoes[i][1]["text"] == botoes[i][2]["text"] != "":
            return True
    # Colunas
    for j in range(3):
        if botoes[0][j]["text"] == botoes[1][j]["text"] == botoes[2][j]["text"] != "":
            return True
    # Diagonal principal
    if botoes[0][0]["text"] == botoes[1][1]["text"] == botoes[2][2]["text"] != "":
        return True
    # Diagonal inversa
    if botoes[0][2]["text"] == botoes[1][1]["text"] == botoes[2][0]["text"] != "":
        return True
    
    return False

def clicar(i, j):
    global jogador
    
    if botoes[i][j]["text"] == "":
        botoes[i][j]["text"] = jogador
        
        if verificar_vencedor():
            messagebox.showinfo("Fim de Jogo", f"🎉 Jogador {jogador} venceu!")
            reiniciar()
            return
        
        # alterna o jogador
        jogador = "O" if jogador == "X" else "X"

def reiniciar():
    global jogador
    jogador = "X"
    for i in range(3):
        for j in range(3):
            botoes[i][j]["text"] = ""

root = tk.Tk()
root.title("Jogo da Velha - criador -> Henrique S.")

botoes = [[None for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        botoes[i][j] = tk.Button(root, text="", width=20, height=10,
                                 command=lambda i=i, j=j: clicar(i, j))
        botoes[i][j].grid(row=i, column=j)

root.mainloop()

            