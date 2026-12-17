from random import choice

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]

def print_field(board):
    print("\n   0  1  2")
    for r in range(3):
        row_str = "  ".join(cell if cell != ' ' else '_' for cell in board[r])
        print(f"{r}  {row_str}")
    print()

def check_winner(board, player):
    # Проверка строк и столбцов
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    # Проверка двух диагоналей
    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_draw(board):
    return all(cell != ' ' for row in board for cell in row)

mode = input("Выберите режим (1 - два игрока, 2 - против компьютера): ").strip()
vs_ai = (mode == "2")

current_player = 'X'
print_field(field)

while True:
    if vs_ai and current_player == 'O':
        free_cells = [(r, c) for r in range(3) for c in range(3) if field[r][c] == ' ']
        row, col = choice(free_cells)
        print(f"Ход компьютера (O): {row},{col}")
    else:
        move = input(f"Ход игрока {current_player} (формат строка,столбец): ").strip()
        try:
            parts = move.replace(" ", ",").split(",")
            parts = [p for p in parts if p != ""]
            row, col = int(parts[0]), int(parts[1])
            
            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("Ошибка: координаты должны быть от 0 до 2.")
                continue
            if field[row][col] != ' ':
                print("Ошибка: эта клетка уже занята.")
                continue
        except (ValueError, IndexError):
            print("Ошибка: введите две цифры от 0 до 2 через запятую (например: 1,1).")
            continue

    field[row][col] = current_player
    print_field(field)

    if check_winner(field, current_player):
        print(f"Победил игрок {current_player}!")
        break
    if is_draw(field):
        print("Ничья!")
        break

    current_player = 'O' if current_player == 'X' else 'X'
