

def display_board(board):
  
  print(' ' + board[6] + ' ' + '|' + ' ' + board[7] + ' ' + '|' + ' ' + board[8] + ' ')
  print('-----------')
  print(' ' + board[3] + ' ' + '|' + ' ' + board[4] + ' ' + '|' + ' ' + board[5] + ' ')
  print('-----------')
  print(' ' + board[0] + ' ' + '|' + ' ' + board[1] + ' ' + '|' + ' ' + board[2] + ' ')

def player_input():
  user_input = input("Player 1: Do you want to be X or O? (Enter X or O): ").upper()
  
  while user_input != 'X' and user_input != 'O':
    print("Incorrect input.")
    user_input = input("Do you want to be X or O? (Enter X or O): ").upper()
  
  p1 = user_input
  
  if p1 == 'X':
    p2 = 'O'
  else:
    p2 = 'X'
    
  return (p1,p2)

def place_marker(board, marker, position):
  board[position - 1] = marker

def win_check(board, mark):
  win_types = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
  
  for win in win_types:
    if board[win[0]] == board[win[1]] == board[win[2]] == mark:
      return True
  
  return False
  
import random

def choose_first():
  number = random.randint(1,2)
  print('Player ' + str(number) + ' goes first.')
  return number

def space_check(board, position):
  return board[position - 1] == ' '

def full_board_check(board):
  for space in board:
    if space == ' ':
      return False
  return True

def player_choice(board):
  user_input = input("Enter a number between 1-9 inclusive: ")
  
  while not user_input.isnumeric() or not(1 <= int(user_input) <= 9):
    print("Incorrect input.")
    user_input = input("Enter a number between 1-9 inclusive: ")
  
  while not space_check(board, int(user_input)):
    print("That space is taken.")
    user_input = input("Enter another number between 1-9 inclusive: ")
    
    while not user_input.isnumeric() or not(1 <= int(user_input) <= 9):
      print("Incorrect input.")
      user_input = input("Enter a number between 1-9 inclusive: ")
    
  return int(user_input)

def replay():
  user_input = input("Do you want to play again? (Y/N): ").lower()
  
  while user_input != 'y' and user_input != 'n':
    print("Incorrect input.")
    user_input = input("Do you want to play again? (Y/N): ").lower()
    
  return user_input == 'y'
  
print('Welcome to Tic Tac Toe!')

while True:
  board = [' '] * 9
  player1_marker, player2_marker = player_input()
  turn = choose_first()
  game_on = True
  
  while game_on:
    display_board(board)
      
    if turn == 1:
      print(f"Player {turn}'s move.")
      place_marker(board, player1_marker, player_choice(board))
        
      if win_check(board, player1_marker):
        display_board(board)
        print("Player 1 wins!")
        game_on = False
      elif full_board_check(board):
        display_board(board)
        print("Tie!")
        game_on = False
      else:
        turn = 2
      
    else:
      print(f"Player {turn}'s move.")
      position = player_choice(board)
      place_marker(board, player2_marker, position)

      if win_check(board, player2_marker):
        display_board(board)
        print("Player 2 wins!")
        game_on = False
      elif full_board_check(board):
        display_board(board)
        print("Tie game!")
        game_on = False
      else:
          turn = 1
          
  if not replay():
    print("Thanks for playing!")
    break