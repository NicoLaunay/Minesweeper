from functionsGame import *
from functionsPrintASCII import *
import os

os.system('cls' if os.name == 'nt' else 'clear')

SIZE = int(input("Quelle taille de jeu souhaitez-vous ? (nombre de cases de côté): "))
if SIZE > 52:
    SIZE = 52
NBMINES = int(input("Combien de mines souhaitez-vous ? "))
if NBMINES > SIZE*SIZE:
    NBMINES = SIZE*SIZE
TXTLEGEND = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
minesMarked = 0

# # TEST
# minesMap = [[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
#            ]
# SIZE = 30
# NBMINES = 1

minesMap = minesMapGenerate(SIZE, NBMINES)
nbAdjacentMap = minesContactMapGenerate(minesMap)
mapToPrint = [[0]*SIZE for _ in range(SIZE)]
cellsToPrint = [[False]*SIZE for _ in range(SIZE)]

isGameOver = False
hasWon = False
nbCellsRevealed = 0
nbSafeCells = SIZE*SIZE - NBMINES

printAsciiMapSmall(mapToPrint, 1)
print()

while not isGameOver:
    isMarking = False

    print(f"Il reste {NBMINES - minesMarked} mines")
    print("Pour révéler une case, entrez des coordonnées (ex: b2)")
    commande = input("Pour marquer une mine, entrez la commande 'mark' suivie de coordonnées (ex: mark b2): ")

    if commande[:4] == "mark":
        coord = commande[5:]
        isMarking = True
    else:
        coord = commande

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
                if isMarking:
                    cellsToPrint[cLine][cCol] = True
                    mapToPrint[cLine][cCol] = '@'
                    minesMarked += 1
                else:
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
            print(r" ____                         _ ")
            print(r"|  _ \                       | |")
            print(r"| |_) |_ __ __ ___   _____   | |")
            print(r"|  _ <| '__/ _` \ \ / / _ \  | |")
            print(r"| |_) | | | (_| |\ V / (_) | |_|")
            print(r"|____/|_|  \__,_| \_/ \___/  (_)")
        else:
            print(r" ____   ____   ____  __  __ ")
            print(r"|  _ \ / __ \ / __ \|  \/  |")
            print(r"| |_) | |  | | |  | | \  / |")
            print(r"|  _ <| |  | | |  | | |\/| |")
            print(r"| |_) | |__| | |__| | |  | |")
            print(r"|____/ \____/ \____/|_|  |_|")
            break

    printAsciiMapSmall(mapToPrint, 1)
    print()

