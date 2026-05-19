class player:
  name =""
  symbol=""
  
  def choose_name(self):
    while True:
      name=input("Enter your name (letters only): ")
      if name.isalpha():
          self.name =name
          break
      print ("Invalid name.plz try again")


  def choose_symbol(self):
    while True:
        symbol = input("Choose symbol (x/o): ").strip().upper()
        if symbol == 'X' or symbol == 'O':
            self.symbol = symbol
            break
        print("Invalid symbol. Please try again.")


class grid:
  grid=[]

  def display_grid(grid):
       print("\n")
       print(f" {grid[0]} | {grid[1]} | {grid[2]} ")
       print("---|---|---")
       print(f" {grid[3]} | {grid[4]} | {grid[5]} ")
       print("---|---|---")
       print(f" {grid[6]} | {grid[7]} | {grid[8]} ")
       print("\n")


  def update_grid(self,symbol,choice):
        if self.is_valid_move(choice) :
          self.grid[choice-1]=symbol
  def is_valid_move(self ,choice):

           choice-=1
           i=int (cell /3)
           j =cell %3
           if gride [i][j]== player1_symbol or gride [i][j]== player2_symbol:
              print("this cell is not avalable")
              return False
           return True
  def is_full(self):
    for i in range(3):
      for j in range(3):
        if grid [i][j]=="":
          return False

 
class Menu:
    def display_main(self):
        print("WELCOME TO TIC TAC TOE\n\n")
        print("==============================")
        print(" X Tic Tac Toe - Start Menu ")
        print("==============================")
        print("1. Start Game")
        print("2. Exit")
        print("==============================")
        choice = input("Enter your choice: ")
        return choice

    def display_end(self):
        print("==============================")
        print("1. Start New Game")
        print("2. Exit")
        print("==============================")
        choice = input("Enter your choice: ")
        return choice


class game:
 def __init__(self):
        self.player1 = player()
        self.player2 = player()
        self.grid = grid()
        self.menu = Menu()
        self.current_player = None


 def start_game():
  
 def turn(self ):
    if turn_player1==True:
      turn_player1=False
      print("its "(self.player1)" turn")
    else:
      print("its "(self.player1)" turn")
 def check_win(grid,player1_symbol,player2_symbol):

  #rows
   
  grid.is_full()=True
  player1_symbol_count=0
  player1_symbol_count=0
  for i  in range(3):
    for j  in range(3):
      if grid [i][j]== player1_symbol:
        player1_symbol_count+=1
        player2_symbol=0
        if player1_symbol_count==3:
          game=False
          winner=self.player1
          return game,winner
      if grid [i][j]== player2_symbol:
        player2_symbol_count+=1
        player1_symbol=0
        if player2_symbol_count==3:
          game=False
          winner=self.player2
          return game,winner
         grid.is_full()=True
        player1_symbol_count=0
        player1_symbol_count=0
  # columns
  for i  in range(3):
    for j  in range(3):
      for k in range(3):
        if i+k<=2:
          if grid[i+k][j]==player1_symbol
           player1_symbol_count+=1
           player2_symbol=0
           if player1_symbol_count==3:
             game=False
             winner=player1
             return game,winner
           if grid[i+k][j]==player2_symbol
            player2_symbol_count+=1
            player1_symbol=0
            if player2_symbol_count==3:
             game=False
             winner=player2
             return game,winner
             grid.is_full()=True
        player1_symbol_count=0
        player1_symbol_count=0
  # diagonal
  for i  in range(3):
    for j  in range(3):
      for k in range(3):
        if i+k<=2 and i+k<+2:
          if grid[i+k][j+k]==player1_symbol
           player1_symbol_count+=1
           player2_symbol=0
           if player1_symbol_count==3:
             game=False
             winner=player1
             return game,winner
           if grid[i+k][j+k]==player2_symbol
            player2_symbol_count+=1
            player1_symbol=0
            if player2_symbol_count==3:
             game=False
             winner=player2
             return game,winner
          else:
            game=True
            winner=""
            return game,winner
             grid.is_full()=True
        player1_symbol_count=0
        player1_symbol_count=0
       
  
 def restart_game():
   pass
 def quit_game():
   pass
 


menu.m1
m1.display_main()

