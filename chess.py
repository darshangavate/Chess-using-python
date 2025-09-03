import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 8, 8
SQUARE_SIZE = WIDTH // COLS

WHITE = (240, 217, 181)
BROWN = (181, 136, 99)
BLACK = (0, 0, 0)







class Piece:
    def __init__(self, color):
        self.color = color

    def symbol(self):
        return "?"

class Pawn(Piece):
    def symbol(self):
        return "P" if self.color == "white" else "p"

    def is_valid(self, board, start_pos, end_pos):
        sx, sy=start_pos
        ex, ey=end_pos
        direction = 1 if self.color == "white" else -1
        start = 1 if self.color == "white" else 6


        if sy==ey and ex == sx+direction and board[ex][ey] is None:
            return True
        if sy==ey and ex == start + 2*direction and board[sx+direction][sy] is None and board[ex][ey] is None:
            return True
        if abs(ey-sy)==1 and sx == start and ex == sx + 2*direction and board[ex][ey] is not None and board[ex][ey].color != self.color:
            return True
        return False

class Rook(Piece):
    def symbol(self):
        return "R" if self.color == "white" else "r"
    
    def is_valid(self, board, start_pos, end_pos):
        sx, sy=start_pos
        ex, ey=end_pos

        if sx != ex and sy != ey:
            return False  

        if sx==ex :
            step = 1 if ey>sy else -1
            for y in range(sy+step,ey,step):
                if board[sx][y] is not None:
                    return False

        if sy==ey:
            step=1 if ex>sx else -1
            for x in range(sx+step,ex,step):
                if board[x][sy] is not None:
                    return False

        dest_piece = board[ex][ey]
        if dest_piece is None:
            return True
        elif dest_piece.color != self.color:
            return True
        else:
            return False

class Knight(Piece):
    def symbol(self):
        return "N" if self.color == "white" else "n"

    def is_valid(self, board, start_pos, end_pos):
        sx, sy=start_pos
        ex, ey=end_pos

        if board[ex][ey] is not None and board[ex][ey].color == self.color:
            return False

        if (abs(ex-sx)==1 and abs(ey-sy)==2) or (abs(ex-sx)==2 and abs(ey-sy)==1):
            return True

        return False
        
class Bishop(Piece):
    def symbol(self):
        return "B" if self.color == "white" else "b"

    def is_valid(self, board, start_pos, end_pos):
        sx, sy=start_pos
        ex, ey=end_pos

        if board[ex][ey] is not None and board[ex][ey].color == self.color:
            return False
        if abs(ex-sx)!= abs(ey-sy) :
            return False

        
        stepx=1 if ex>sx else -1
        stepy=1 if ey>sy else -1
        x, y = sx + stepx, sy + stepy


        while x != ex and y != ey:
            if board[x][y] is not None:
                return False
            x += stepx
            y += stepy
        return True



class Queen(Piece):
    def symbol(self):
        return "Q" if self.color == "white" else "q"

class King(Piece):
    def symbol(self):
        return "K" if self.color == "white" else "k"

def setup_board():
    board = [[None for _ in range(8)] for _ in range(8)]
    for i in range(8):
        board[1][i] = Pawn("white")
        board[6][i] = Pawn("black")
    piece_order = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
    for i in range(8):
        board[0][i] = piece_order[i]("white")
        board[7][i] = piece_order[i]("black")
    return board

board = setup_board()

# === PYGAME WINDOW ===
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chess")

FONT = pygame.font.SysFont('Arial', 32)


def display_board(board):
    for row in board:
        for cell in row:
            if cell is None:
                print(".", end=" ")
            else:
                print(cell.symbol(), end=" ")
        print()
    print()

def main():
    board = setup_board()
    turn = "white"

    while True:
        display_board(board)
        move = input("Enter your move as: start_row start_col end_row end_col: ")
        sx, sy, ex, ey = map(int, move.split())

        piece = board[sx][sy]
        if piece is None:
            print("No piece at the starting position.")
            continue

        if piece.color != turn:
            print(f"It's {turn}'s turn! You cannot move the opponent's piece.")
            continue

        if not piece.is_valid(board, (sx, sy), (ex, ey)):
            print("Invalid move for this piece.")
            continue

        # If passed, move piece:
        board[ex][ey] = piece
        board[sx][sy] = None

        # Switch turn
        turn = "black" if turn == "white" else "white"


if __name__ == "__main__":
    main()
