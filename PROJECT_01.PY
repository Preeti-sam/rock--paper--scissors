import random
's for stone'
'p for paper'
'sc for scissors'
print("Welcome to the Stone, Paper, Scissors Game!")
print("Instructions:")
print("Enter s for stone, p for paper, and sc for scissors.")
options = ['stone', 'paper', 'scissors']
you = input("Enter your choice (s/p/sc): ")
computer = random.choice(options)
youdict = {'s': 'stone', 'p': 'paper', 'sc': 'scissors'}
you = youdict.get(you)
print(f"you chose: {you}\ncomputer chose: {computer}")
if you ==  computer:
    print("It's a tie!")
else :
     if you == 'stone' and computer == 'paper':
        print("You lose!")
     elif you == 'paper' and computer == 'stone':
        print("You win!")
     elif you == 'scissors' and computer == 'paper':
        print("You win!")
     elif you == 'paper' and computer == 'scissors':
        print("You lose!")
     elif you == 'scissors' and computer == 'stone':
        print("You lose!")
     elif you == 'stone' and computer == 'scissors':
       print("You win!")                  
     else:
      print("Invalid input! Please enter s, p, or sc")
