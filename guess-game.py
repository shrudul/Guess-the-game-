import random
#This is logic of game
def logic(ran, max_num):
  num = 0
  i = 0
  while (num != ran):
    num = int(input("Enter your number:  "))
    i += 1
    if((num <= 0) or (num > max_num)):
      print("Invalid Choice!!! Please choice between the range!!!")
      
    elif(num > ran):
      print("Your number is high")

    elif(num < ran):
      print("Your number is low")

  print("You winn! Congrats!!!")
  print(f"Number of Guesses = {i}")


#This is Frontend of game
print("***************************************")
print("Welcome to the 'Guess the Number' game")
print("***************************************")

print("1. Easy")
print("2. Medium")
print("3. Hard")
print("4. Impossibile")
level = int(input("\nchoose Difficulti Level: "))

if(level == 1):
  max_num = 10
  logic(random.randint(1,10), max_num)

elif(level == 2):
  max_num = 50
  logic(random.randint(1,50), max_num)

elif(level == 3):
  max_num = 100
  logic(random.randint(1,100), max_num)

elif(level == 4):
  max_num = 1000
  logic(random.randint(1,1000), max_num)

else:
  print("Invalid choice!! \n Please Enter between (1 to 4)")


