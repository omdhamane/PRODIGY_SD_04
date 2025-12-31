import tkinter as tk
from tkinter import messagebox

# ---------- Sudoku Logic ----------

def find_empty(board):
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None


def is_valid(board, row, col, num):
    if num in board[row]:
        return False

    for i in range(9):
        if board[i][col] == num:
            return False

    box_x = (col // 3) * 3
    box_y = (row // 3) * 3

    for i in range(3):
        for j in range(3):
            if board[box_y + i][box_x + j] == num:
                return False

    return True


def solve(board):
    empty = find_empty(board)
    if not empty:
        return True

    row, col = empty

    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num

            if solve(board):
                return True

            board[row][col] = 0

    return False


# ---------- GUI Helpers ----------

def get_board():
    board = []

    for r in range(9):
        row = []
        for c in range(9):
            value = cells[r][c].get()
            if value == "":
                row.append(0)
            elif value.isdigit() and 1 <= int(value) <= 9:
                row.append(int(value))
            else:
                messagebox.showerror("Invalid Input", "Only numbers 1–9 allowed")
                return None
        board.append(row)

    return board


def display_solution(board):
    for r in range(9):
        for c in range(9):
            cells[r][c].delete(0, tk.END)
            cells[r][c].insert(0, str(board[r][c]))


def solve_sudoku():
    board = get_board()
    if board and solve(board):
        display_solution(board)
    elif board:
        messagebox.showerror("No Solution", "This Sudoku cannot be solved")


def clear_grid():
    for r in range(9):
        for c in range(9):
            cells[r][c].delete(0, tk.END)


# ---------- GUI Setup ----------

window = tk.Tk()
window.title("Sudoku Solver")
window.geometry("480x560")
window.resizable(False, False)
window.configure(bg="#0f172a")

tk.Label(
    window,
    text="🧩 Sudoku Solver",
    font=("Segoe UI", 20, "bold"),
    bg="#0f172a",
    fg="white"
).pack(pady=10)

main_frame = tk.Frame(window, bg="#020617", padx=10, pady=10)
main_frame.pack()

cells = [[None for _ in range(9)] for _ in range(9)]

# Create 3x3 boxes
for box_row in range(3):
    for box_col in range(3):
        box = tk.Frame(
            main_frame,
            bg="#020617",
            highlightbackground="white",
            highlightthickness=2
        )
        box.grid(
            row=box_row,
            column=box_col,
            padx=5,
            pady=5
        )

        for r in range(3):
            for c in range(3):
                row = box_row * 3 + r
                col = box_col * 3 + c

                entry = tk.Entry(
                    box,
                    width=3,
                    font=("Segoe UI", 14),
                    justify="center",
                    relief="flat"
                )
                entry.grid(row=r, column=c, padx=2, pady=2)

                cells[row][col] = entry

# Buttons
btn_frame = tk.Frame(window, bg="#0f172a")
btn_frame.pack(pady=15)

tk.Button(
    btn_frame,
    text="Solve Sudoku",
    command=solve_sudoku,
    bg="#2563eb",
    fg="white",
    width=15,
    relief="flat",
    cursor="hand2"
).grid(row=0, column=0, padx=8)

tk.Button(
    btn_frame,
    text="Clear",
    command=clear_grid,
    bg="#334155",
    fg="white",
    width=15,
    relief="flat",
    cursor="hand2"
).grid(row=0, column=1, padx=8)

window.mainloop()
