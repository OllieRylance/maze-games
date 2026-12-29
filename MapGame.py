from pynput import keyboard
from pynput.keyboard import Key

map1 = [
    [1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,0,0,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,1,0,0,1,0,1],
    [1,0,0,0,1,1,1,0,0,0,1],
    [1,0,1,1,1,1,1,1,1,0,1],
    [1,0,0,0,1,1,1,0,0,0,1],
    [1,0,1,0,0,1,0,0,1,0,1],
    [1,0,1,1,0,1,0,1,1,0,1],
    [1,0,0,0,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1]]

player1 = ['↓',1,1]

def printMap(player,map):
    print(' ')
    for i, line in enumerate(map):
        temp = []
        for ii, spot in enumerate(line):
            if player[1] == i and player[2] == ii:
                temp.append(player[0])
            else:
                temp.append(str(spot)) 
        print(' '.join(temp))

def turnLeft(player):
    if player[0] == '↑':
        player[0] = '←'
    elif player[0] == '←':
        player[0] = '↓'
    elif player[0] == '↓':
        player[0] = '→'
    elif player[0] == '→':
        player[0] = '↑'
    return player

def moveForwards(player):
    if player[0] == '↑':
        player[1] = player[1] - 1
    elif player[0] == '←':
        player[2] = player[2] - 1
    elif player[0] == '↓':
        player[1] = player[1] + 1
    elif player[0] == '→':
        player[2] = player[2] + 1
    return player

def isBlockInfront(player,map):
    if player[0] == '↑' and map[player[1] - 1][player[2]] == 1:
        return True
    elif player[0] == '←' and map[player[1]][player[2] - 1] == 1:
        return True
    elif player[0] == '↓' and map[player[1] + 1][player[2]] == 1:
        return True
    elif player[0] == '→' and map[player[1]][player[2] + 1] == 1:
        return True

printMap(player1,map1)

up = [{keyboard.Key.up}]
left = [{keyboard.Key.left}]
right = [{keyboard.Key.right}]

current = set()

def upFunc(player,map): 
    if not isBlockInfront(player,map):
        player = moveForwards(player)
    printMap(player,map)

def leftFunc(player,map):
    player = turnLeft(player)
    printMap(player,map)

def rightFunc(player,map):
    player = turnLeft(turnLeft(turnLeft(player)))
    printMap(player,map)

def on_press(key):
    if any([key in COMBO for COMBO in up]):
        current.add(key)
        if any(all(k in current for k in COMBO) for COMBO in up):
            upFunc(player1,map1)
    if any([key in COMBO for COMBO in left]):
        current.add(key)
        if any(all(k in current for k in COMBO) for COMBO in left):
            leftFunc(player1,map1)
    if any([key in COMBO for COMBO in right]):
        current.add(key)
        if any(all(k in current for k in COMBO) for COMBO in right):
            rightFunc(player1,map1)

def on_release(key):
    if any([key in COMBO for COMBO in up]):
        current.remove(key)
    if any([key in COMBO for COMBO in left]):
        current.remove(key)
    if any([key in COMBO for COMBO in right]):
        current.remove(key)

with keyboard.Listener(on_press, on_release) as listener:
    listener.join()