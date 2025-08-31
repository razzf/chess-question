import re


board = []


def main():
    """Procedural steps of the program."""
    # Create and show the empty board.
    ini_board()
    print(
        "\nWelcome to 'A Chess Question'\n\n"
        "You can set up a chess board state, with 1 white figure (pawn or "
        "king) and up to 16 black figures, and the programme calculates which"
        " black figures your white figure can take.\n"
    )

    # Ask the user to input a white chess piece and where it is on the board.
    white_piece = choose_white()
    # Place the white chess piece on the board.
    update_board(*white_piece)
    print_board()

    # Ask the user to input coordinates of up to 16 black pieces on the board.
    black_pieces = choose_black(white_piece)
    # Place the black chess piece(s) on the board.
    for black_piece in black_pieces:
        update_board("x", *black_piece)

    # Show the final board and display coordinates of pieces that can be taken.
    print_board()
    print_coordinates(take_pieces(*white_piece, board),white_piece)
    exit()


# Dictionaries to map the list coordinates to the chess board format.
rows = {"8": 0, "7": 1, "6": 2, "5": 3, "4": 4, "3": 5, "2": 6, "1": 7}
columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}


def ini_board():
    # Initializes the chess board as an empty 8x8 nested list.
    for i in range(8):
        inner_list = []
        for j in range(8):
            inner_list.append(" ")
        board.append(inner_list)


def print_board():
    # Prints the board with the chess board typical format added.
    row_numbers = ["8", "7", "6", "5", "4", "3", "2", "1"]
    output = [
        f"{row_numbers}| {n1} | {n2} | {n3} | {n4} | {n5} | {n6} | {n7} | {n8} |\n"
        for row_numbers, (n1, n2, n3, n4, n5, n6, n7, n8) 
        in zip(row_numbers, board)
    ]
    print("  _a_ _b_ _c_ _d_ _e_ _f_ _g_ _h_")
    print(*output, sep="  --- --- --- --- --- --- --- --- \n")


def choose_white():    
    while True:
        try:
            # Prompts the user to select a white piece and its coordinates.
            # Allowing uppercase coordinates, white spaces, and selected
            # piece is case-insensitive.
            piece, coordinates = validation_choose_white(
                input(
                    "Please select one white piece and specify its position "
                    "(coordinates) on the chess board.\n"
                    "The following pieces can be chosen: pawn, king\n"
                    "Please enter the piece by its name and the coordinates, "
                    "e.g. 'pawn b7':\n"
                ).strip().lower()
            )
        # Any ValueError results in reprompting the user for correct input.
        except ValueError:
            pass
        else:
            for key, value in columns.items():
                if coordinates[0] == key:
                    column = value
            for key, value in rows.items():
                if coordinates[1] == key:
                    row = value
            print(
                f"White {piece} successfully added on position "
                f"'{coordinates}'.\n")
            return piece, row, column


def validation_choose_white(user_input):
    # Checks the user input following the predefined format. 
    list_of_available_pieces = ["pawn", "king"]
    if re.search(r"^[a-z]+ [a-h][1-8]$", user_input):
        piece, coordinates = re.findall(r"\w+", user_input)
        if piece in list_of_available_pieces:
            # Checks that pawn isn't placed on the first row.
            if piece == "pawn" and coordinates[1] == "1":
                print(
                    "In the rules of traditional chess, white pawns "
                    "can never naturally reach row 1 on the chess "
                    "board.\n"
                )
                raise ValueError
            else:
                return piece, coordinates
        else:
            print(
                "The selected piece is not in the list of available "
                "pieces.\n"
            )
            raise ValueError
    else:
        print("The input does not match the predefined format.\n")
        raise ValueError


def choose_black(white_piece):
    black_pieces = []
    black_pieces_print = []
    print(
        "Please enter the position (coordinates) of at least one black piece "
        "on the board.\nSubsequently you can enter more black pieces "
        "(in total up to 16).\nIf you want to finish entering the black "
        "pieces, please enter: 'done'."
    )    
    i = 16          # Maximum number of black pieces to be able to place.
    while i > 0:
        try:
            # Prompts the user to select black pieces and their coordinates.
            # Allowing uppercase coordinates and white spaces.
            user_input = (
                input(
                    "Please enter the coordinates, e.g. 'h8', "
                      "only one at a time:\n"
                      ).strip().lower()
            )
            if i < 16 and user_input == "done":
                i = 0
            else:
                coordinates, [row, column] = validation_choose_black(
                    user_input, i, black_pieces, white_piece
                    )
                black_pieces_print.append(*coordinates)
                black_pieces_print.sort()
                black_pieces.append([row, column])
                i -= 1
                print(f"Black piece successfully added on position "
                        f"'{coordinates[0]}'.\nList of black pieces so far: "
                        f"{', '.join(str(_) for _ in black_pieces_print)}\n")
        # Any ValueError results in reprompting the user for correct input.
        except ValueError:
            pass
    return black_pieces


def validation_choose_black(user_input, i, black_pieces, white_piece):
    # Assures that at least one black piece is entered.
    if i == 16 and user_input == "done":
        print("Please add at least one black piece.\n")
        raise ValueError
    # Checks the user input following the predefined format.
    elif re.search(r"^[a-h][1-8]$", user_input):
        coordinates = re.findall(r"\w+", user_input)
        column = columns.get(coordinates[0][0])
        row = rows.get(coordinates[0][1])
        # Checks for already occupied squares.
        if row == white_piece[1] and column == white_piece[2]:
            print("White piece already on this position.\n")
            raise ValueError
        elif [row, column] in black_pieces:
            print("Black piece already on this position.\n")
            raise ValueError
        else:
            return coordinates, [row, column]
    else:
        print("The input does not match the predefined format.\n")
        raise ValueError


def update_board(piece, row, column):
    # Updates the board with a particular piece on a specific position.
    board[row][column] = piece[0]


def take_pieces(piece, x, y, board):
    taken_pieces = []

    if piece == "pawn":
        # The pawn captures one step diagonally forward (upwards).
        # Therefore only 2 squares can be accessed by the pawn for capturing.

        # Added boundary checks before attempting to access elements.
        if x - 1 >= 0:
            if y - 1 >= 0 and board[x - 1][y - 1] != " ":
                taken_pieces.append([x - 1, y - 1])
            if y + 1 < len(board[0]) and board[x - 1][y + 1] != " ":
                taken_pieces.append([x - 1, y + 1])

    elif piece == "king":
        # The king captures one step to every direction.
        # Therefore 8 surrounding squares can be accessed by the king.

        # Added boundary checks before attempting to access elements.
        if x + 1 < len(board) and y < len(board[0]):
            if board[x + 1][y] != " ":
                taken_pieces.append([x + 1, y])
        if x + 1 < len(board) and y - 1 >= 0:
            if board[x + 1][y - 1] != " ":
                taken_pieces.append([x + 1, y - 1])
        if x + 1 < len(board) and y + 1 < len(board[0]):
            if board[x + 1][y + 1] != " ":
                taken_pieces.append([x + 1, y + 1])
        if x - 1 >= 0 and y - 1 >= 0:
            if board[x - 1][y - 1] != " ":
                taken_pieces.append([x - 1, y - 1])
        if x - 1 >= 0 and y < len(board[0]):
            if board[x - 1][y] != " ":
                taken_pieces.append([x - 1, y])
        if x - 1 >= 0 and y + 1 < len(board[0]):
            if board[x - 1][y + 1] != " ":
                taken_pieces.append([x - 1, y + 1])
        if y - 1 >= 0:
            if board[x][y - 1] != " ":
                taken_pieces.append([x, y - 1])
        if y + 1 < len(board[0]):
            if board[x][y + 1] != " ":
                taken_pieces.append([x, y + 1])

    return taken_pieces


def print_coordinates(taken_pieces, white_piece):
    # Inverting dictionaries in order to display the chess board format.
    inv_rows = {v: k for k, v in rows.items()}
    inv_columns = {v: k for k, v in columns.items()}

    inv_row_white = inv_rows.get(white_piece[1])
    inv_col_white = inv_columns.get(white_piece[2])

    if not taken_pieces:
        print(
            f"No black pieces can be taken with the white {white_piece[0]} "
            f"on {inv_col_white}{inv_row_white}."
        )

    else:
        inv_taken_pieces = []
        for piece in taken_pieces:
            row, col = piece
            inv_row_black = inv_rows.get(row)
            inv_col_black = inv_columns.get(col)
            if inv_row_black and inv_col_black:
                inv_taken_pieces.append(f"{inv_col_black}{inv_row_black}")
                inv_taken_pieces.sort()
        print(
            f"Black pieces on the following positions can be taken with the "
            f"white {white_piece[0]} on {inv_col_white}{inv_row_white}:\n"
            f"{', '.join(i for i in inv_taken_pieces)}"
        )


if __name__ == "__main__":
    main()




# Uncertainties about requirements:
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#
# 1) It is not described in the instructions, if the black pieces are anonymous or specified pieces.
# [Each side starts with 16 specified pieces: eight pawns, two bishops, two knights, two rooks, one queen, and one king]
# Hoever, since the black pieces are not moving or taking any white piece, there is no need to specify them. And even if they remain anonymous,
# placing them on the board without limitations, e.g. no pawns in the first row), does not violate the rules of traditional chess.
# >>> Therefore black pieces remain anonymous (indicated on the printed board with an 'x').
#
# 2) In the rules of traditional chess, white pawns can never naturally reach row 1 on the chess board. 
# This is because they start on row 2 and can only move forward towards row 8, where they must be promoted to another piece.
# >>> Therefore it is assumed and consequently implemented in this program, that white pawns cannot be placed in row 1.
#
# 3) >>> It is assumed that the user is familiar with the chess board format, i.e. no detailed explanation about the column and row labels is given.
#
# 4) >>> For a better understanding of the board state, the board is printed twice: Firstly after the white piece is chosen and secondly, after the
# black pieces are chosen. This provides also a better overview for the final result, which black pieces can be taken by the white piece.
