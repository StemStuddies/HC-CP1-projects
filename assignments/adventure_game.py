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
events = []

def safeinput(mess = "", opt = [], nopemes = "that was not one of the options"):
    do = 0
    while True:
        do = input(mess)
        if do in opt:
            break
        else:
            print(nopemes)


print("your a miner who is supplying your freind who is a steampunk. \n but with increasing tension between the rebels you need to act fast.")        
print("you must find and get all the parts to the steampunk dude, but watch out for the rebels.")
def room1(play, event):
    print("you are standing outside the entrance to the mine.")
    time.sleep(1)
    print("you currently have", end="")
    print(*play["inv"], end= "in you're inventory")
    do = safeinput("what would you like to do? 1: go into the mine 2: go out into the wild. \n", ["1","2"])
    if do == "1":
        return 1, play, event
    elif do == "2":
        return 5, play, event
    
def room2(play, event):
    if not "desc2" in event:
        print("you walk into the mine its really dark and spooky but with you're headlamp that flickers on you can see just fine.")
        time.sleep(1)
        event.append("desc2")
    print("you are in the mine theres a tunnel that splits into two.")
    do = safeinput("what do you want to do? go back:1 2:go right or you can go left:3 \n", ["1", "2", "3"])
    if do == "1":
        return 1, play, event
    elif do == "2":
        return 4, play, event
    elif do == "3":
        return 3, play, event

def room3(play, event):
    if not "desc3" in event:
        print("you hear dropping water as you asend into the tunnel you turn the cornor and comeonto a stop. theres not much here.", ["1", "2", "3"])
        time.sleep(1)
        event.append("desc3")
    while True:
        print("your in the left tunnel theres not much just an empty minecart")
        do = safeinput("what do you want to do? go back: 1 investigate the minecart: 2")
        if do == "1":
            return 2, play, event
        elif do == "2":
            if play["inv"] == "dynomite":
                print("you have already collected this item.")
            else:
                print("you investigate further by looking in the minecart and you find dynomite!")
                play["inv"].append("dynomite")

def room4(play, event):
    if not "desc4" in event:
        print("you walk into a tunnel and theres shiney ore weaiving through the wall like vains.")
        time.sleep(1)
        event.append("desc4")
    print("you are in the mining place or the right tunnel.")
    do = safeinput("what would you like to do? go back:1 start mining: 2")
    if do == "1":
        return 2, play, event
    elif do == "2":
        print("___MINING___")
        time.sleep(1)
        print("#__MINING__#")
        time.sleep(1)
        print("##_MINING_##")
        time.sleep(1)
        print("###MINING###")
        time.sleep(1)
        if "ore" in play["inv"]:
            print("YOU MINED SOMETHING NEW the gem!")
            play["inv"].append("gem")
        elif "gem" in play["inv"]:
            print("you mined but you mined nothing new.")
        else:
            print("you sucsessfully mined ore! metal ore has been added to you're inventory.")
            play["inv"].append("gem")
        print("you decide to head back to the main tunnel. since there is nothing else here")
        return 2, play, event

def room5(play, event):
    if not "desc5" in event:
        print("you are in the wilderness a dangerous place the rebels could be advancing here soon you have to hurry.")
        time.sleep(1)
        event.append("desc5")
    else:
        print("your in the wilderness you can go into the heavy tree area. or ")

while True:
    if room == 1:
        room, player, events = room1(player) #you see like this
    #add game win detection.
