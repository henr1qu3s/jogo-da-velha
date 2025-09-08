import tkinter as tk  # janela pro jogo rodar
from tkinter import messagebox  # janela de vitória/empate

jogador = "X"

def verificar_vencedor():
    # Linhas
    for x in range(3):
        if botoes[x][0]["text"] == botoes[x][1]["text"] == botoes[x][2]["text"] != "":
            return True
    # Colunas
    for y in range(3):
        if botoes[0][y]["text"] == botoes[1][y]["text"] == botoes[2][y]["text"] != "":
            return True
    # Diagonal principal
    if botoes[0][0]["text"] == botoes[1][1]["text"] == botoes[2][2]["text"] != "":
        return True
    # Diagonal inversa
    if botoes[0][2]["text"] == botoes[1][1]["text"] == botoes[2][0]["text"] != "":
        return True
    
    return False

def verificar_empate():
    for x in range(3):
        for y in range(3):
            if botoes[x][y]["text"] == "":  # ainda tem espaço vazio
                return False
    return True  # todos os espaços preenchidos

def clicar(x, y):
    global jogador
    
    if botoes[x][y]["text"] == "":
        botoes[x][y]["text"] = jogador
        
        if verificar_vencedor():
            messagebox.showinfo("Fim de Jogo", f"🎉 Jogador {jogador} venceu!")
            reiniciar()
            return
        
        if verificar_empate():
            messagebox.showinfo("Fim de Jogo", "😅 Deu empate!")
            reiniciar()
            return
        
        # alterna o jogador
        jogador = "O" if jogador == "X" else "X"

def reiniciar():
    global jogador
    jogador = "X"
    for x in range(3):
        for y in range(3):
            botoes[x][y]["text"] = ""

# título do jogo
root = tk.Tk()
root.title("Jogo da Velha - criador -> Henrique S.")

botoes = [[None for _ in range(3)] for _ in range(3)]

for x in range(3):
    for y in range(3):
        botoes[x][y] = tk.Button(root, text="", width=20, height=10,
                                 command=lambda x=x, y=y: clicar(x, y))
        botoes[x][y].grid(row=x, column=y)

root.mainloop()  # serve pra iniciar...
