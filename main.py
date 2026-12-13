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
        self.was_seen = False
        self.aligment = aligment
        self.img_path = img_path

    def __str__(self):
        return f"{self.name} : {self.was_seen} [{self.aligment}]"

    def make_seen(self):
        self.was_seen = True

class BingoBoard():
    def __init__(self,size:int,cards ):
        self.size = size
        self.board = []
        self.diagonal_main = []
        self.diagonal_side = []
        self.board_result = [] # 2 last are main diagonal and side diagonal
        self.results = {
            "x" : [],
            "y" : [],
            "d" : [0,0]
        }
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

        for i in range(size):
            self.results["x"].append(0)
            self.results["y"].append(0)

        self.create_diagonal_main()
        self.create_diagonal_side()

    def show_board(self):
        for y in range(self.size):
            for x in range(self.size):
                print(self.board[y][x], end=" | ")
            print("")
            #Counters are no longer printed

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
        if not self.board[y][x].was_seen: #
            # Incrementing the rows [y] and the columns [x] score
            self.results["y"][y] += 1
            self.results["x"][x] += 1
            # Incrementing the diagonals [d] scores
            if f"{x},{y}" in self.diagonal_main:
                self.results["d"][0] +=1
            if f"{x},{y}" in self.diagonal_side:
                self.results["d"][1] +=1
            self.board[y][x].make_seen()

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

n = 3
cards = CardsImporter()

board = BingoBoard(n,cards)
divide()
board.win_col(1)
board.show_board()
divide()

print(board.results)