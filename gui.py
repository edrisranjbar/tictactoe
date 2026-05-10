import tkinter as tk
from tkinter import messagebox

COLORS = {
    "bg": "#2c3e50",       # Dark blue/gray background
    "btn_bg": "#34495e",   # Slightly lighter button background
    "fg_x": "#e74c3c",     # Red for X
    "fg_o": "#f1c40f",     # Yellow for O
    "text": "#ecf0f1",     # Light text
    "reset": "#27ae60"     # Green for reset
}

root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg=COLORS["bg"])
root.resizable(False, False)

buttons = [ [None for _ in range(3)] for _ in range(3) ]
current_player = "X"

def reset_game():
    global current_player
    current_player = "X"
    for r in range(3):
        for c in range(3):
            buttons[r][c].config(text="", state="normal", bg=COLORS["btn_bg"])

def on_click(r, c):
    global current_player
    if buttons[r][c]["text"] == "":
        color = COLORS["fg_x"] if current_player == "X" else COLORS["fg_o"]
        buttons[r][c].config(text=current_player, fg=color, font=("Arial", 20, "bold"))
        
        if check_winner():
            messagebox.showinfo("Winner!", f"Player {current_player} won!")
            reset_game()
        elif check_draw():
            messagebox.showinfo("Draw", "It's a draw!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

def check_draw():
    return all(buttons[r][c]["text"] != "" for r in range(3) for c in range(3))

def check_winner():
    for i in range(3):
        if buttons[i][0]["text"] == buttons[i][1]["text"] == buttons[i][2]["text"] != "": return True
        if buttons[0][i]["text"] == buttons[1][i]["text"] == buttons[2][i]["text"] != "": return True
    if buttons[0][0]["text"] == buttons[1][1]["text"] == buttons[2][2]["text"] != "": return True
    if buttons[0][2]["text"] == buttons[1][1]["text"] == buttons[2][0]["text"] != "": return True
    return False

for r in range(3):
    for c in range(3):
        btn = tk.Button(
            root, text="", font=("Arial", 20, "bold"), width=8, height=3,
            bg=COLORS["btn_bg"], fg=COLORS["text"],
            activebackground="#3e5871", relief="flat",
            command=lambda r=r, c=c: on_click(r, c)
        )
        btn.grid(row=r, column=c, padx=5, pady=5)
        buttons[r][c] = btn

# Reset button
reset_btn = tk.Button(
    root, text="Reset Game", font=("Arial", 12, "bold"),
    bg=COLORS["reset"], fg="white", relief="flat",
    command=reset_game
)
reset_btn.grid(row=3, column=0, columnspan=3, sticky="nsew", padx=5, pady=10)

root.mainloop()
