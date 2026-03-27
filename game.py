import tkinter as tk
from tkinter import messagebox

player = "X"
ai = "0"

root = tk.Tk()
root.title("X n 0")

"""
for i in range(3):
    row = []            
    for j in range(3):
        row.append("")
    board.append(row)
"""
board = [["" for i in range(3)] for i in range(3)]
buttons = [[None for i in range(3)] for i in range(3)]

def checkForWinner(mark):
    for row in board:
        if all(cell == mark for cell in row): 
            return True
        
    for col in range(3):
        if all(board[row][col] == mark for row in range(3)):
            return True
    #diagonal top left > bot right
    if all(board[i][i] == mark for i in range(3)):
        return True
    #diagonal top right > bot left
    if all(board[i][2-i] == mark for i in range(3)):
        return True
    
    return False

def checkForDraw():
    return all(board[r][c] != "" for r in range(3) for c in range(3))

def makeMove(r, c, mark):
    board[r][c] = mark
    buttons[r][c].config(text=mark)

    if mark == player:
        buttons[r][c].config(fg="blue")
    else:
        buttons[r][c].config(fg="red")

    if checkForWinner(mark):
        messagebox.showinfo("Game over",f"{mark} wins!")
        root.quit()
        return True
    
    if checkForDraw():
        messagebox.showinfo("Game over", "DRAW!")
        root.quit()
        return True
    
    return False

def minMax(isMaximizing):
    if checkForWinner(ai):
        return 1
    
    if checkForWinner(player):
        return -1
    
    if checkForDraw():
        return 0
    
    if isMaximizing:
        bestScore = -1000
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = ai
                    score = minMax(False)
                    board[r][c] = ""
                    bestScore = max(bestScore, score)
        return bestScore

    else:
        bestScore = 1000
        for r in range(3):
            for c in range(3):
                if board[r][c] == "":
                    board[r][c] = player
                    score = minMax(True)
                    board[r][c] = ""
                    bestScore = min(bestScore, score)
        return bestScore
    

def bestMove():
    bestScore = -1000
    move = None
    for r in range(3):
        for c in range(3):
            if board[r][c] == "":
                board[r][c] = ai
                score = minMax(False)
                board[r][c] = ""
                if score > bestScore:
                    bestScore = score
                    move = (r, c)

    if move:
        makeMove(move[0], move[1], ai)


def onClick(r,c):
    print(f"Clicked: row {r + 1} / column {c + 1}")

    if board[r][c] != "":
        return
    
    gameOver = makeMove(r, c, player)
    if not gameOver:
        bestMove()


for i in range(3):
    for j in range(3):
        btn = tk.Button(root, text="", font=("Arial", 32, "bold"), width = 6, height = 3, 
                        command=lambda r=i, c=j: onClick(r,c)) #here I use the onClick func I made before
        btn.grid(row=i, column=j, padx=3, pady=3)
        buttons[i][j] = btn

root.mainloop()