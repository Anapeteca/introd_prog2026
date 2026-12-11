import tkinter as tk

jogador_atual = "X"
jogo_acabou = False
tabuleiro = [""] * 9
botoes = []

combinacoes_vitoria = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  
    (0, 4, 8), (2, 4, 6)              
]

def verificar_vencedor():
  for a, b, c in combinacoes_vitoria:
    if tabuleiro[a] != "" and tabuleiro[a] == tabuleiro[b] == tabuleiro[c]:
      return tabuleiro[a]
  return None


def clicar(indice):
  global jogador_atual, jogo_acabou

  if jogo_acabou or tabuleiro[indice] != "":
    return

  tabuleiro[indice] = jogador_atual
  botoes[indice].config(text=jogador_atual)

  vencedor = verificar_vencedor()
  if vencedor:
    status.config(text=f"Jogador '{vencedor}' venceu!")
    jogo_acabou = True
    return

  if "" not in tabuleiro:
    status.config(text="Empate! Deu velha.")
    jogo_acabou = True
    return

  jogador_atual = "O" if jogador_atual == "X" else "X"
  status.config(text=f"Vez do jogador: {jogador_atual}")


def reiniciar():
  global jogador_atual, jogo_acabou, tabuleiro
  jogador_atual = "X"
  jogo_acabou = False
  tabuleiro = [""] * 9
  status.config(text="Vez do jogador: X")

  for botao in botoes:
    botao.config(text="")


janela = tk.Tk()
janela.title("Jogo da Velha")
janela.geometry("300x360")

titulo = tk.Label(janela, text="Jogo da Velha", font=("Arial", 16, "bold"))
titulo.pack(pady=8)

status = tk.Label(janela, text="Vez do jogador: X", font=("Arial", 11))
status.pack(pady=4)

frame = tk.Frame(janela)
frame.pack(pady=10)

for i in range(9):
  btn = tk.Button(
      frame,
      text="",
      width=5,
      height=2,
      font=("Arial", 16, "bold"),
      command=lambda idx=i: clicar(idx)
  )
  btn.grid(row=i // 3, column=i % 3, padx=3, pady=3)
  botoes.append(btn)

btn_reiniciar = tk.Button(janela, text="Reiniciar", font=("Arial", 10), command=reiniciar)
btn_reiniciar.pack(pady=6)

janela.mainloop()