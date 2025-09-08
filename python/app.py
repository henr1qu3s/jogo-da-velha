import tkinter as tk  # janela pro jogo rodar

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
            resultado["text"] = f"🎉 Jogador {jogador} venceu!"
            desativar_botoes()
            return
        
        if verificar_empate():
            resultado["text"] = "😅 Deu empate!"
            desativar_botoes()
            return
        
        # alterna o jogador
        jogador = "O" if jogador == "X" else "X"

def desativar_botoes():
    for x in range(3):
        for y in range(3):
            botoes[x][y]["state"] = "disabled"

def reiniciar():
    global jogador
    jogador = "X"
    resultado["text"] = "Jogo em andamento..."
    for x in range(3):
        for y in range(3):
            botoes[x][y]["text"] = ""
            botoes[x][y]["state"] = "normal"

# título do jogo
root = tk.Tk()
root.title("Jogo da Velha - criador -> Henrique S.")

botoes = [[None for _ in range(3)] for _ in range(3)]

for x in range(3):
    for y in range(3):
        botoes[x][y] = tk.Button(root, text="", width=20, height=10,
                                 command=lambda x=x, y=y: clicar(x, y))
        botoes[x][y].grid(row=x, column=y)

# Label para mostrar resultado
resultado = tk.Label(root, text="Jogo em andamento...", font=("Arial", 14))
resultado.grid(row=3, column=0, columnspan=3, pady=10)

# Botão de reiniciar
btn_reiniciar = tk.Button(root, text="🔄 Reiniciar", command=reiniciar)
btn_reiniciar.grid(row=4, column=0, columnspan=3, pady=5)

root.mainloop()
