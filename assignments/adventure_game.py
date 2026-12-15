#hunter card, text based adventure game.
import time
import random
room = 1
player = {
    "hp": 10,
    "stamina": 10,
    "strength": 1,
    "inv": []
}
def stupidproof(mess = "", opt = [], nopemes = "that was not one of the options"):
    do = 0
    while True:
        do = input(mess)
        if do in opt:
            break
        else:
            print(nopemes)
        

def room1(player, stuff):


while True:
    if room == 1:
        player = room1(player) #you see like this
    #add game win detection.
