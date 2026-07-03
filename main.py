global board
board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def displayboard():
    print(f" {board[0][0]} | {board[0][1]} | {board[0][2]}")
    print("-----------")
    print(f" {board[1][0]} | {board[1][1]} | {board[1][2]}")
    print("-----------")
    print(f" {board[2][0]} | {board[2][1]} | {board[2][2]}")

def resetboard():
    global board
    board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
    ]

def detectwinner():
    #rows
    if board[0][0] != " " and board[0][1] != " " and board[0][2] != " " and board[0][0] == board[0][1] == board[0][2]:
        displayboard()
        print("============")
        print(f"{board[0][0]} wins!")
        print("============")
        playagain()
    elif board[1][0] != " " and board[1][1] != " " and board[1][2] != " " and board[1][0] == board[1][1] == board[1][2]:
        displayboard()
        print("============")
        print(f"{board[1][0]} wins!")
        print("============")
        playagain()
    elif board[2][0] != " " and board[2][1] != " " and board[2][2] != " " and board[2][0] == board[2][1] == board[2][2]:
        displayboard()
        print("============")
        print(f"{board[2][0]} wins!")
        print("============")
        playagain()

    #columns
    if board[0][0] != " " and board[1][0] != " " and board[2][0] != " " and board[0][0] == board[1][0] == board[2][0]:
        displayboard()
        print("============")
        print(f"{board[0][0]} wins!")
        print("============")
        playagain()
    elif board[0][1] != " " and board[1][1] != " " and board[2][1] != " " and board[0][1] == board[1][1] == board[2][1]:
        displayboard()
        print("============")
        print(f"{board[0][1]} wins!")
        print("============")
        playagain()
    elif board[0][2] != " " and board[1][2] != " " and board[2][2] != " " and board[0][2] == board[1][2] == board[2][2]:
        displayboard()
        print("============")
        print(f"{board[0][2]} wins!")
        print("============")
        playagain()

    #diagonals
    if board[0][0] != " " and board[1][1] != " " and board[2][2] != " " and board[0][0] == board[1][1] == board[2][2]:
        displayboard()
        print("============")
        print(f"{board[0][0]} wins!")
        print("============")
        playagain()
    elif board[0][2] != " " and board[1][1] != " " and board[2][0] != " " and board[0][2] == board[1][1] == board[2][0]:
        displayboard()
        print("============")
        print(f"{board[0][2]} wins!")
        print("============")
        playagain()

def playagain():
    while True:
        print("1. Play Again.\n2. Main Menu\n3. Quit")
        try:
            choice = int(input("Enter: "))
        except ValueError:
            print("Please enter a number.")
            return
        match choice:
            case 1:
                resetboard()
                displayboard()
                playermove()
            case 2:
                main()
            case 3:
                print("Quitting Tic Tac Toe...")
                exit()

def detectdraw():
    draw = False
    a = 0
    b = 0
    c = 0
    for x in board[0]:
        if x != " ":
            a += 1
    for x in board[1]:
        if x != " ":
            b += 1
    for x in board[2]:
        if x != " ":
            c += 1

    if a == b == c == 3:
        draw = True
    return draw

def main():
    print("=================")
    print("=- Tic Tac Toe -=")
    print("=================")
    print("1. Play\n2. Quit")
    try:
        choice = int(input("Enter: "))
    except ValueError:
        print("Please enter a number.")
        return
    match choice:
        case 1:
            resetboard()
            displayboard()
            playermove()
        case 2:
            print("Quitting Tic Tac Toe...")
            exit()


def playermove():
    while True:
        global side
        print(f"Player {side} choose your input from boxes (1-9)")
        try:
            move = int(input("Enter: "))
        except ValueError:
            print("Please enter a number.")
            return
        if move > 9 or move < 1:
            print("Please enter digits in between (1 & 9) don't be an idiot.")
            return
        move -= 1
        row = move // 3
        column = move % 3
        if board[row][column] == " ":
            board[row][column] = side
            detectwinner()
            draw = detectdraw()
            if draw == True:
                print("============")
                print("Its a draw!")
                print("============")
                return
            switchside()
            displayboard()
        else:
            print("That square is already taken. Please try again.")
            return
    

def switchside():
    global side
    if side == "X":
        side = "O"
    elif side == "O":
        side = "X"

side = "X"


while True:
    main()