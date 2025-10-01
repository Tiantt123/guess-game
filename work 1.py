import random
from random import randint
tries=6
g=randint(1,10)

while True:
        for i in range(tries):
         guess=int(input("guess a number from 1-10, you have 6 tries"))
         if guess == g:
          print("yay correct")
        else:
         tries -= 1
        print(f"wrong tries left:{tries}")

        if tries==0:
           print("game over")





           yn=input(print("play again y/n"))
           if yn=="y":
             game
           else:
                print("thanks for playing")




    

    










    