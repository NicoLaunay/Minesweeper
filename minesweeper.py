from functionsGame import *
from functionsPrintASCII import *
import os

SIZE = 10
NBMINES = 1
TXTLEGEND = "abcdefghijklmnopqrstwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

minesMap = minesMapGenerate(SIZE, NBMINES)
nbAdjacentMap = minesContactMapGenerate(minesMap)
mapToPrint = [[0]*SIZE for _ in range(SIZE)]
cellsToPrint = [[False]*SIZE for _ in range(SIZE)]

isGameOver = False
hasWon = False
nbCellsRevealed = 0
nbSafeCells = SIZE*SIZE - NBMINES

os.system('cls' if os.name == 'nt' else 'clear')
printAsciiMapSmall(mapToPrint, 1)
print()

while not isGameOver:

    print(f"Mode {NBMINES} mines")
    coord = input(f"Quelle case voulez-vous déminer ? (format b2, c3, a6, etc...) : ")

    # Récupération des coordonnées des lignes et colonnes
    if coord[0] in TXTLEGEND:
        col = coord[0]
        line = coord[1:]
    else:
        col = coord[-1:]
        line = coord[:-1]

    # Conversion de col et line en entiers
    col = TXTLEGEND.find(col)
    line = int(line)

    # On initialise la liste des cellules à vérifier
    cellsToCheck = [[line, col]]

    # ON BOUCLE DANS LA LISTE DES CELLULES A VERIFIER :
    while cellsToCheck:

        cLine = cellsToCheck[0][0]
        cCol = cellsToCheck[0][1]

        if cellsToPrint[cLine][cCol]:
            cellsToCheck.remove([line, col])
            continue
        else:
            # ON TESTE SI LA CASE CONTIENT UNE MINE :
            if minesMap[cLine][cCol] == 1:
                isGameOver = True
                break
            else:
                # On enregistre la case comme révélée
                cellsToPrint[cLine][cCol] = True
                nbCellsRevealed += 1
                # On vérifie si le joueur a gagné
                if nbCellsRevealed == nbSafeCells:
                    isGameOver = True
                    hasWon = True

                # AJOUT DE LA NOUVELLE CASE REVELEE A MapToPrint
                # Si c'est une case avec des mines adjacentes :
                if nbAdjacentMap[cLine][cCol] > 0:
                    mapToPrint[cLine][cCol] = nbAdjacentMap[cLine][cCol]
                # Si c'est une case sans mine adjacente :
                else:
                    mapToPrint[cLine][cCol] = "-"
                    cellsToCheck = findEmptyCellsOnSide(nbAdjacentMap, cellsToPrint, cellsToCheck, cCol, cLine)

                # On supprime de la liste la cellule qu'on vient de révéler
                cellsToCheck.remove([cLine, cCol])

    os.system('cls' if os.name == 'nt' else 'clear')

    if isGameOver:
        if hasWon:
            print(" ____                         _ ")
            print("|  _ \                       | |")
            print("| |_) |_ __ __ ___   _____   | |")
            print("|  _ <| '__/ _` \ \ / / _ \  | |")
            print("| |_) | | | (_| |\ V / (_) | |_|")
            print("|____/|_|  \__,_| \_/ \___/  (_)")
        else:
            print(" ____   ____   ____  __  __ ")
            print("|  _ \ / __ \ / __ \|  \/  |")
            print("| |_) | |  | | |  | | \  / |")
            print("|  _ <| |  | | |  | | |\/| |")
            print("| |_) | |__| | |__| | |  | |")
            print("|____/ \____/ \____/|_|  |_|")
            break

    printAsciiMapSmall(mapToPrint, 1)
    print()

