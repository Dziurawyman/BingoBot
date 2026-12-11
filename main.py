import random as rd 
# Automatyczna tarcza do gry
# Założenia:    n oznacza długość boku planszy
#               n w rzędzie,kolumnie lub przecięciu znaków oznaczają wygraną


# W Bingo kart nie
n = 5

def divide():
    print("===========================================")

class card():
    def __init__(self):
        self.cardname = "Nazwa"
        self.wasseen = 0

class BingoBoard():
    def __init__(self,size:int ):
        self.size = size
        self.board = []
        self.board_result = [] # 2 last are main diagonal and side diagonal
        for i in range(size):
            x = []
            for j in range(size):
                x.append(0)
            self.board.append(x)

        for i in range(size+2):
            self.board_result.append(0)

    def showBoard(self):
        for i,element in enumerate(self.board):
            print(f'{element} {self.board_result[i]}')
            if self.size-1 == i:
                print(f'MD:{self.board_result[i+1]},SD:{self.board_result[i+2]}')

    def changePosition(self,x:int,y:int,new_element:str):
        if x < 0 or x>=self.size:
            print("Error, x was out of board bounds")
        if y < 0 or y>=self.size:
            print("Error, y was out of board bounds")
        self.board[x][y] = new_element

    def win_row(self,row:int):
        for y in range(self.size):
                self.changePosition(row,y,1)

    def win_col(self,col:int):
        for y in range(self.size):
                self.changePosition(y,col,1)

    def win_diagonal_main(self):
        position = 0
        for i in range(self.size):
            self.changePosition(position,position,1)
            position +=1


    def win_diagonal_side(self):
        position = self.size-1
        for i in range(self.size):
            self.changePosition(position,position,1)
            position -= 1

board = BingoBoard(n)
board.showBoard()

divide()

board.win_row(1)
board.showBoard()