from random import random
from math import floor

# Fonction générant une map de taille [size] avec un point de départ et d'arrivée aléatoires
def mapGenerate(size):
    map = []
    mapLabels = []
    for line in range(size):
        map.append([0])
        mapLabels.append([0])
        for col in range(size-1):
            map[line].append(0)
            mapLabels[line].append(0)

    xStart = floor((size) * random())
    yStart = floor((size) * random())
    xExit = floor((size) * random())
    yExit = floor((size) * random())

    map[yStart][xStart] = "X"
    mapLabels[yStart][xStart] = "ent"
    mapLabels[yExit][xExit] = "ext"

    return map, mapLabels, xStart, yStart, xExit, yExit

# Fonction générant une map de démineur de taille [size] avec des mines placées aléatoirement
def minesMapGenerate(size, nbMines):

    map = [[0]*size for _ in range(size)]

    for i in range(nbMines):
        # On essaie de placer la mine en vérifiant si l'emplacement est dèjà occupé
        isMinePlaced = False
        while not isMinePlaced:
            xMine = floor((size) * random())
            yMine = floor((size) * random())
            if map[yMine][xMine] == 1:
                continue
            else:
                map[yMine][xMine] = 1
                isMinePlaced = True

    return map


def countMinesAround(minesMap, x, y):
    
    # On définit les xmin et xmax à regarder (gestion des cas de bordure)
    xmin = x - 1
    xmax = x + 1
    if x == 0:
        xmin = x
    elif x == (len(minesMap) - 1):
        xmax = x

    # On définit les ymin et ymax à regarder (gestion des cas de bordure)
    ymin = y - 1
    ymax = y + 1
    if y == 0:
        ymin = y
    elif y == (len(minesMap) - 1):
        ymax = y

    minesAround = 0
    for xAround in range(xmin, xmax + 1):
        for yAround in range(ymin, ymax + 1):
            if (minesMap[yAround][xAround] == 1) and ((xAround,yAround) != (x,y)):
                minesAround += 1
    
    return minesAround
            

def minesContactMapGenerate(minesMap):
    SIZE = len(minesMap)
    minesContactMap = [[0]*SIZE for _ in range(SIZE)]
    for line in range(SIZE):
        for col in range(SIZE):
            if minesMap[line][col] == 1:
                minesContactMap[line][col] = -1
            else:
                minesContactMap[line][col] = countMinesAround(minesMap, col, line)

    return minesContactMap


def findEmptyCellsOnSide(nbAdjacentMap, cellsToPrint, cellsToCheck, x, y):
    
    # On définit les xmin et xmax à regarder (gestion des cas de bordure)
    xmin = x - 1
    xmax = x + 1
    if x == 0:
        xmin = x
    elif x == (len(nbAdjacentMap) - 1):
        xmax = x

    # On définit les ymin et ymax à regarder (gestion des cas de bordure)
    ymin = y - 1
    ymax = y + 1
    if y == 0:
        ymin = y
    elif y == (len(nbAdjacentMap) - 1):
        ymax = y

    minesAround = 0
    for xCheck in range(xmin, xmax + 1):
        for yCheck in range(ymin, ymax + 1):
            if not cellsToPrint[yCheck][xCheck] and ([yCheck, xCheck] not in cellsToCheck):
                if nbAdjacentMap[yCheck][xCheck] >= 0:
                    cellsToCheck.append([yCheck, xCheck])
                    # print(f"append {cellsToCheck}")

    return cellsToCheck
