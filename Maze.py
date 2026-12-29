map1 = [
    [0,0,0,0],
    [0,0,1,0],
    [1,0,0,0],
    [0,1,0,0]]

player1 = ['↑',2,2]

#↑ ↓ → ←

def addPlayer(player,map):
    map[player[1]][player[2]] = player[0]

def printMap(map):
    for line in map:
        for i, spot in enumerate(line):
            line[i] = str(spot) 
        print(' '.join(line))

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

def examExample():
    map = [
           [0,0,0,0],
           [0,0,1,0],
           [1,0,0,0],
           [0,1,0,0]
          ]
    
    player = ['↑',2,2]
    
    while isBlockInfront(player,map):
        player = turnLeft(player)
        if isBlockInfront(player,map):
            player = turnLeft(turnLeft(player))
        moveForwards(player)
    
    moveForwards(player)

    addPlayer(player,map)
    printMap(map)

addPlayer(player1,map1)
printMap(map1)
print(' ')
examExample()