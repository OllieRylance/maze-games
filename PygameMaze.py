import pygame
import sys

def polyPointer(player):
    if player[0] == '↑':
        return [
                (player[1] * 50, player[2] * 50 + 50),
                (player[1] * 50 + 50, player[2] * 50 + 50),
                (player[1] * 50 + 25, player[2] * 50)
               ]
    elif player[0] == '←':
        return [
                (player[1] * 50 + 50, player[2] * 50 + 50),
                (player[1] * 50 + 50, player[2] * 50),
                (player[1] * 50, player[2] * 50 + 25)
               ]
    elif player[0] == '↓':
        return [
                (player[1] * 50, player[2] * 50),
                (player[1] * 50 + 50, player[2] * 50),
                (player[1] * 50 + 25, player[2] * 50 + 50)
               ]
    elif player[0] == '→':
        return [
                (player[1] * 50, player[2] * 50),
                (player[1] * 50, player[2] * 50 + 50),
                (player[1] * 50 + 50, player[2] *50 + 25)
               ]

def turnLeft(player, polyPoints):
    if player[0] == '↑':
        player[0] = '←'
        polyPoints[0] = polyPointer(player)
    elif player[0] == '←':
        player[0] = '↓'
        polyPoints[0] = polyPointer(player)
    elif player[0] == '↓':
        player[0] = '→'
        polyPoints[0] = polyPointer(player)
    elif player[0] == '→':
        player[0] = '↑'
        polyPoints[0] = polyPointer(player)
    return player

def moveForward(player, polyPoints):
    if player[0] == '↑':
        player[2] = player[2] - 1
        polyPoints[0] = polyPointer(player)
    elif player[0] == '←':
        player[1] = player[1] - 1
        polyPoints[0] = polyPointer(player)
    elif player[0] == '↓':
        player[2] = player[2] + 1
        polyPoints[0] = polyPointer(player)
    elif player[0] == '→':
        player[1] = player[1] + 1
        polyPoints[0] = polyPointer(player)
    
def isBlockInfront(player, map):
    if player[0] == '↑' and map[player[2] - 1][player[1]] == 1:
        return True
    elif player[0] == '←' and map[player[2]][player[1] - 1] == 1:
        return True
    elif player[0] == '↓' and map[player[2] + 1][player[1]] == 1:
        return True
    elif player[0] == '→' and map[player[2]][player[1] + 1] == 1:
        return True
    else:
        return False

def printMap(map, screen, wallSize):
    for i, line in enumerate(map):
        for ii, spot in enumerate(line):
            if spot == 1:
                pygame.draw.rect(screen, (165, 42, 42), (ii * wallSize, i * wallSize, wallSize, wallSize))

def game(player, map, wallSize):
    width = len(map[0]) * 50
    height = len(map) * 50
    screen = pygame.display.set_mode((width,height))

    polyPoints = [polyPointer(player)]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    if not isBlockInfront(player,map):
                        moveForward(player,polyPoints)
                    #print('up', player, isBlockInfront(player,map))
                elif event.key == pygame.K_LEFT:
                    player = turnLeft(player,polyPoints)
                    #print('left', player, isBlockInfront(player,map))
                elif event.key == pygame.K_RIGHT:
                    player = turnLeft(turnLeft(turnLeft(player,polyPoints),polyPoints),polyPoints)
                    #print('right', player, isBlockInfront(player,map))

        screen.fill((0,0,0))
        pygame.draw.polygon(screen, (0,0,255), polyPoints[0])
        printMap(map, screen, wallSize)
        pygame.display.update()

def main():
    map1 = [
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1],
            [1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,1,0,1],
            [1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1],
            [1,0,1,0,1,1,1,1,1,0,1,1,1,1,1,1,1,1,0,1,0,1],
            [1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,1],
            [1,0,1,1,1,0,1,1,1,1,1,1,1,1,1,1,0,1,1,1,0,1],
            [1,0,1,0,1,0,1,0,0,0,0,0,0,0,0,1,0,1,0,0,0,1],
            [1,0,1,0,1,0,1,0,1,1,1,1,1,1,0,1,0,1,0,1,0,1],
            [0,0,1,0,1,0,1,0,1,0,0,0,0,1,0,1,0,1,0,1,0,1],
            [1,1,1,0,1,0,0,0,1,0,0,0,0,1,0,1,0,1,0,1,0,1],
            [1,0,1,0,1,0,1,0,1,0,0,0,0,1,1,1,0,1,0,1,0,1],
            [1,0,1,0,0,0,1,0,1,0,0,0,0,0,0,1,0,1,0,1,0,1],
            [1,0,1,0,1,1,1,0,1,1,1,1,1,1,0,1,0,1,0,1,1,1],
            [1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1,0,1,0,0],
            [1,0,1,0,1,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,0,1],
            [1,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0,1,1,1,0,1],
            [1,0,1,0,1,1,1,1,1,1,1,0,1,1,1,1,1,1,0,1,0,1],
            [1,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1],
            [1,0,1,1,0,1,1,1,1,1,1,1,1,1,1,1,0,1,1,1,0,1],
            [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
        ]
    player1 = ['↑',1,9]
    wallSize = 50
    game(player1, map1, wallSize)

main()