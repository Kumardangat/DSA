from tkinter import *

r = Tk()
r.title("Tic Tac Toe")
r.geometry("320x380")
r.resizable(False, False)

board = [""] * 9
player = "X"
wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

status = Label(r, text="Player X's Turn", font=("Arial", 16, "bold"))
status.pack(pady=10)

frame = Frame(r)
frame.pack()

def check():
    for a,b,c in wins:
        if board[a] == board[b] == board[c] != "":
            status.config(text=f"🎉 Player {board[a]} Wins!")
            for btn in buttons:
                btn.config(state=DISABLED)
            return
    if "" not in board:
        status.config(text="🤝 Draw!")

def play(i):
    global player
    if board[i] == "":
        board[i] = player
        buttons[i].config(text=player, state=DISABLED)
        check()
        player = "O" if player == "X" else "X"
        if "" in board:
            status.config(text=f"Player {player}'s Turn")

def reset():
    global board, player
    board = [""] * 9
    player = "X"
    status.config(text="Player X's Turn")
    for b in buttons:
        b.config(text="", state=NORMAL)

buttons = []
for i in range(9):
    btn = Button(
        frame,
        text="",
        font=("Arial", 24, "bold"),
        width=4,
        height=2,
        command=lambda i=i: play(i),
    )
    btn.grid(row=i//3, column=i%3, padx=3, pady=3)
    buttons.append(btn)

Button(
    r,
    text="New Game",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    command=reset,
).pack(pady=15)

r.mainloop()