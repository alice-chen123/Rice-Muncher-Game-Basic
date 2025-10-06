import time, os, random
from art import *

print(text2art("Rice  Muncher !"))
# -------------------- #
# variables
board = [[" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "],
         [" ", " ", " ", " ", " ", " ", " ", " ", " "]]

blank = " "
rice = "o"
gold = "g"
poop = "p"
bomb = "b"
player = "웃"
board[4][4] = player

round = 0
score = 0
times_hit = 0
picked_rice = 0
picked_gold = 0
stepped_poop = 0

have_rice = False
have_gold = False
step_poop = False


# -------------------- #
# board functions
def print_board():
  for i in board:
    print(i)


def delete_piece(piece):
  for i in range(len(board)):
    for e in range(len(board[i])):
      if board[i][e] == piece:
        board[i][e] = blank


def place(piece):
  while True:
    one = random.randint(0, 8)
    two = random.randint(0, 8)
    if board[one][two] == blank:
      board[one][two] = piece
      break


# -------------------- #
# score and movement functions
def rice_score():
  global score, picked_rice, have_rice
  score += 1
  picked_rice += 1
  have_rice = True


def gold_score():
  global score, picked_gold, have_gold
  score += 10
  picked_gold += 1
  have_gold = True


def poop_score():
  global score, stepped_poop, step_poop
  score -= 10
  stepped_poop += 1
  step_poop = True


def moving():
  if board[row][column] == rice:
    rice_score()
  if board[row][column] == gold:
    gold_score()
  if board[row][column] == poop:
    poop_score()
  board[row][column] = player


# -------------------- #
# printing
time.sleep(0.5)
print(
  "Welcome new victi- I mean new player! \nThis is rice muncher!!\nA game all about collecting your favorite thing in the world, RICE!!!\n"
)
time.sleep(0.5)
print(
  "In this game you are but a poor little farmer whose sole purpose in life is to collect rice so that you can eat a nice warm meal for dinner.\n"
)
time.sleep(0.5)
print("The rules of the game are very simple.\n")
time.sleep(0.5)
print("You have to collect up to 50 pieces of rice.\n")
time.sleep(0.5)
print(
  "Rice on the board is worth 1 piece.\nGolden rice is worth 10 pieces.\nBut be careful because if you step in poop, you drop 10 pieces because you are very clumsy.\n"
)
time.sleep(0.5)
print("And also, if you hit the border, you will drop 1 piece of rice. :(\n")
time.sleep(0.5)
print("It all sounds very simple right?\n")
time.sleep(0.5)
print(
  "That should be all you need to know. \nIt might be long I'm sorry about that :(\n"
)
time.sleep(0.5)
input("Press enter when you are ready. ")
# -------------------- #
# main program
while True:
  round += 1
  os.system("clear")
  # -------------------- #
  # laying out the field
  if round % 4 == 0:
    delete_piece(rice)
  if round % 4 == 0 and round > 4:
    delete_piece(gold)
  if round % 5 == 0 and round > 5:
    delete_piece(poop)
  for i in range(2):
    place(rice)
  if round > 3 and random.randint(1, 3) == 1:
    place(gold)
  if round > 4 and random.randint(1, 3) == 1:
    place(poop)
# -------------------- #
# printing
  print(
    "--------------------\n\nThese are your variables to look out for: \n  rice : o\n  golden rice : g\n  poop : p\n\n--------------------\n"
  )
  time.sleep(0.5)
  print("This is your current field.\nIt is currently round " + str(round) +
        ".\n")
  if times_hit == 0:
    print("You have currently not hit the border once.\n")
  elif times_hit == 1:
    print("You have hit the border only once.\n")
  else:
    print("You have hit the border " + str(times_hit) + " times.\n")
  time.sleep(0.5)
  print_board()
  # -------------------- #
  # player movements
  while True:
    move = int(
      input(
        "These are your options: \n  (1) move up\n  (2) move down\n  (3) move left\n  (4) move right\n  (5) end game\nWhat would you like to do? "
      ))
    if (0 < move < 6):
      time.sleep(0.5)
      break
    time.sleep(0.5)
    if (move == 0):
      print(
        "\nHey! You can't choose not to move! \nYou're going to die of starvation if you don't collect more rice!\n"
      )
    else:
      print(
        "\nThat is an invalid move. \nChoose one of the options that are given to you.\n"
      )
    time.sleep(0.5)
# -------------------- #
# direction of player moving
  if (move == 1):
    direction = "up"
  elif (move == 2):
    direction = "down"
  elif (move == 3):
    direction = "left"
  elif (move == 4):
    direction = "right"
  elif (move == 5):
    print("You ended the game!")
    time.sleep(1.5)
    break
# -------------------- #
# spaces player wants to move
  print("\nYou can move up to 8 spaces in any direction.")
  while True:
    num = int(input("How many spaces do you want to move " + direction + "? "))
    if (0 < num < 9):
      time.sleep(0.5)
      break
    time.sleep(0.5)
    if (num == 0):
      print(
        "\nYou chose a direction to move in and you don't want to move any spaces at all? That's not how you play a game! \nTry again.\n"
      )
    else:
      print("\nHey! That's an invalid move! You can't do that! \nTry again.\n")
    time.sleep(0.5)
# -------------------- #
# program moves player on the board
  thing = False
  hit = False
  for times in range(num):
    for row in range(len(board)):
      for column in range(len(board[row])):
        if board[row][column] == player:
          thing = True
          board[row][column] = blank
          if move == 1:
            if row == 0:
              hit = True
              board[row][column] = player
              break
            row -= 1
            moving()

          if move == 2:
            if row == 8:
              hit = True
              board[row][column] = player
              break
            row += 1
            moving()

          if move == 3:
            if column == 0:
              hit = True
              board[row][column] = player
              break
            column -= 1
            moving()

          if move == 4:
            if column == 8:
              hit = True
              board[row][column] = player
              break
            column += 1
            moving()
          break
      if thing or hit:
        thing = False
        break
    if hit:
      times_hit += 1
      score -= 1
      break
# -------------------- #
# printing for player to know
  if score < 0:
    score = 0

  if num == 1:
    print("\nYou moved 1 space " + direction + ". \n")
  else:
    print("\nYou moved " + str(num) + " spaces " + direction + ". \n")

  if have_rice and have_gold:
    print("You have gained some rice and some golden rice!")
    have_rice = False
    have_gold = False
    time.sleep(0.5)
  if have_rice and not (have_gold):
    print("You have gained some rice.")
    have_rice = False
    time.sleep(0.5)
  if have_gold and not (have_rice):
    print("Oooh, You gained some golden rice!")
    time.sleep(0.5)
    have_gold = False
  if stepped_poop:
    print("Eww, you stepped in poop! Disgusting!!")
    time.sleep(0.5)
    stepped_poop = False
  if hit:
    print("Oh nyoo! You hit the border and dropped some rice! :'(")
# -------------------- #
# to end game when player reaches goal
  if (score >= 50):
    print(
      "You did it! \nYou have collected enough rice to eat dinner for today!\n"
    )
    time.sleep(0.5)
    print("Now all you have to do is cook the rice!\n")
    time.sleep(0.75)
    print("That is if you know how to cook the rice . . .")
    time.sleep(1)
# -------------------- #
# prints the scores of the player
  print("--------------------\n\nThese are your current scores:")
  time.sleep(0.5)
  print("  score : " + str(score))
  time.sleep(0.5)
  print("  total rice gained : " + str(picked_rice))
  time.sleep(0.5)
  print("  total golden rice gained : " + str(picked_gold))
  time.sleep(0.5)
  print("  total poop stepped in : " + str(stepped_poop))
  time.sleep(0.5)
  print("\n--------------------")
  time.sleep(1)
# -------------------- #
# ending the program / finalization
os.system("clear")
print("--------------------\n\nThese are your final scores : ")
time.sleep(0.25)
print("  round ended : " + str(round))
time.sleep(0.25)
print("  final score : " + str(score))
time.sleep(0.25)
print("  total rice gained : " + str(picked_rice))
time.sleep(0.25)
print("  total golden rice gained : " + str(picked_gold))
time.sleep(0.25)
print("\n--------------------")
time.sleep(0.5)
# -------------------- #
# extras
if (move == 5):
  print("The game ended because you chose to end the game.")
  time.sleep(0.25)
  if times_hit == 0:
    print("You ended the game without hitting the border once!\n")
  elif times_hit == 1:
    print("You ended the game while only hitting the border once!\n")
  else:
    print("You tried your best. :(\n")
  time.sleep(0.5)
elif (score > 50):
  print("The game ended because you got enough rice to eat for dinner!!!")
  time.sleep(0.25)
  if times_hit == 0:
    print("Amazing! You finished the game without hitting the border once!\n")
  elif times_hit == 1:
    print(
      "Good Job! You finished the game while only hitting the border once!\n")
  else:
    print(
      "You did good! You finished the game but hit the border multiple times. :(\n"
    )
  time.sleep(0.5)
print("This is your final field.\n")
print_board()
# -------------------- #