import random as rd
from enum import Enum

# Automatyczna tarcza do gry
# Założenia:    n oznacza długość boku planszy
#               n w rzędzie,kolumnie lub przecięciu znaków oznaczają wygraną


# W Bingo karty nie powtarzają się na planszy
# łącznie kart w zbiorze jest 50

def divide():
    print("===========================================")

def CardsImporter():
    """Imports cards from text file, and converts them into objects"""
    cards = []
    path = "Cards.txt"
    file = open(path,"r", encoding="utf-8")
    cards_raw = file.readlines()
    splited_cards = []
    # Spliting cards by "," to get name and aligment
    for card in cards_raw:
        card = card.split(",")
        card[1] = card[1].strip("\n")
        splited_cards.append(card)
    # Adding img_paths created from card names
    for card in splited_cards:
        img_path = str(card[0])
        img_path = img_path.replace(" ","_").lower()
        cards.append(Card(card[0],card[1],img_path))
    return cards

class CardAligment(Enum):
    Good = 0
    Neutral = 1
    bad = 2

class Card():
    def __init__(self,name:str,aligment:CardAligment,img_path):
        self.name = name
        self.wasseen = False
        self.aligment = aligment
        self.img_path = img_path

    def __str__(self):
        return f"{self.name} : {self.wasseen} [{self.aligment}]"

    def was_seen(self):
        self.wasseen = True

class BingoBoard():
    def __init__(self,size:int,cards ):
        self.size = size
        self.board = []
        self.diagonal_main = []
        self.diagonal_side = []
        self.board_result = [] # 2 last are main diagonal and side diagonal
        self.avaliable_cards = cards.copy()
        # Creates 2D grid and places random cards inside
        for i in range(size):
            x = []
            for j in range(size):
                id = rd.randint(0, len(self.avaliable_cards) - 1)
                card = self.avaliable_cards[id]
                self.avaliable_cards.pop(id)
                x.append(card)
            self.board.append(x)
        # TODO: Replace board_result with a list of 3 elements: One for x,y and diagonals
        for i in range(size+2):
            self.board_result.append(0)

        self.create_diagonal_main()
        self.create_diagonal_side()

    def show_board(self):
        for y in range(self.size):
            for x in range(self.size):
                print(self.board[y][x], end=" | ")
            print(f"{self.board_result[y]}",end="")
            if self.size - 1 == y:
                print(f' MD:{self.board_result[y + 1]},SD:{self.board_result[y + 2]}')
            print("")

    def create_diagonal_main(self):
        for i in range(self.size):
            self.diagonal_main.append(f"{i},{i}")


    def create_diagonal_side(self):
        position = self.size-1
        for i in range(self.size):
            self.diagonal_side.append(f"{position},{i}")
            position -= 1

    def change_position(self,x:int,y:int):
        if x < 0 or x>=self.size:
            print("Error, x was out of board bounds")
            return
        if y < 0 or y>=self.size:
            print("Error, y was out of board bounds")
            return
        if self.board[x][y].wasseen != 1: #
            self.board_result[y] +=1
            # Add diagonals
            if f"{x},{y}" in self.diagonal_main:
                self.board_result[self.size] +=1
            if f"{x},{y}" in self.diagonal_side:
                self.board_result[self.size+1] +=1
        self.board[x][y].was_seen()

    def win_row(self,row:int):
        for y in range(self.size):
                self.change_position(row,y)

    def win_col(self,col:int):
        for y in range(self.size):
                self.change_position(y,col)

    def win_diagonal_main(self):
        for i in range(self.size):
            self.change_position(i,i)


    def win_diagonal_side(self):
        position = self.size-1
        for i in range(self.size):
            self.change_position(position,i)
            position -= 1

#cards = [("Karta1",CardAligment.Neutral),]
n = 5
cards = CardsImporter()

board = BingoBoard(n,cards)
divide()
board.win_diagonal_side()
board.show_board()
divide()