import random as rd 
# Automatyczna tarcza do gry
# Założenia:    n oznacza długość boku planszy
#               n w rzędzie,kolumnie lub przecięciu znaków oznaczają wygraną


# W Bingo karty nie powtarzają się na planszy
# łącznie kart w zbiorze jest 50

cards = ["Karta1","Karta2","Karta3","Karta4","Karta5",]
n = 5

def divide():
    print("===========================================")

class Card():
    def __init__(self,name):
        self.name = name
        self.wasseen = 0

    def __str__(self):
        return f"{self.name} : {self.wasseen}"

    def wasSeen(self):
        self.wasseen = 1

class BingoBoard():
    def __init__(self,size:int ):
        self.size = size
        self.board = []
        self.board_result = [] # 2 last are main diagonal and side diagonal
        for i in range(size):
            x = []

            for j in range(size):
                id = rd.randint(0, len(cards) - 1)
                card = Card(cards[id])
                x.append(card)
            self.board.append(x)

        for i in range(size+2):
            self.board_result.append(0)

    def showBoard(self):
        for y in range(self.size):
            for x in range(self.size):
                print(self.board[y][x], end=" ")
            if self.size - 1 == y:
                print(f'MD:{self.board_result[y + 1]},SD:{self.board_result[y + 2]}')
            print("")

    def changePosition(self,x:int,y:int,new_element:str):
        if x < 0 or x>=self.size:
            print("Error, x was out of board bounds")
        if y < 0 or y>=self.size:
            print("Error, y was out of board bounds")
        self.board[x][y].wasSeen()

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
divide()
board.showBoard()