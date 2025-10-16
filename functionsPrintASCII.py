# Fonction qui imprime une représentation ASCII d'une map
# ----------------------------------------------------------------------------------------
def printAsciiMapSmall(map, coordinates=0): # la map doit être au format: [[ligne1][ligne2][ligne3]]
    xLegend = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    SIZE = len(map[0])

    #On affiche la légende supérieure
    if coordinates == 1:
        print("  ", end="")
        for col in range(SIZE):
            print(f" {xLegend[col]}", end="")
        print()

    print("  ", end="")
    for col in range(SIZE):
        print(" _", end="")
    print()
    for line in range(SIZE):

        if coordinates == 1:
            if line < 10:
                print(" ", end="")
            print(line, end="")

        for col in range(SIZE):
            print("|", end="")
            if map[line][col] != 0:
                print(map[line][col], end="")
            else:
                print("_", end="")
        print("|")

    if coordinates == 1:
        print("  ", end="")
        for col in range(SIZE):
            print(f" {xLegend[col]}", end="")
        print()



# Fonction qui imprime une représentation ASCII d'une map avec des labels sur les cases et
# un sizing au choix
# ----------------------------------------------------------------------------------------
def printAsciiMapBig(map, size, mapLabels): # size >= 2
    mapWidth = len(map[0])
    mapHeight = len(map)
    xSize = size*3 - 1
    ySize = size - 1
    xContent = xSize//2
    yContent = ySize//2
    xLabel = [xContent - 1, xContent, xContent + 1]

    # On dessine la limite supérieure de la carte
    print(" ", end="")
    for col in range(mapWidth):
        for x in range(xSize):
            print("_", end="")
        print(" ", end="")
    print()

    # On dessine chaque ligne de case de la carte
    for line in range(mapHeight):
        # On dessine chaque ligne d'ASCII de chaque case, sauf la dernière
        for y in range(ySize):
            print("|", end="")
            for col in range(mapWidth):
                for x in range(xSize):

                    # On teste si on doit afficher un label ou le contenu
                    mustPrintLabel = (mapLabels[line][col] != 0) and ((x in xLabel) and (y == 0))
                    mustPrintContent = (map[line][col] != 0) and ((x,y) == (xContent,yContent))
                    if mustPrintLabel and size > 2:
                        print(mapLabels[line][col][x - (xContent-1)], end="")
                    elif mustPrintContent:
                        print(map[line][col], end="")
                    else:
                        print(" ", end="")

                print("|", end="")
            print()

        # On ferme le bas de chaque case
        print("|", end="")
        for col in range(mapWidth):
            for x in range(xSize):
                print("_", end="")
            print("|", end="")
        print()



# # -----------------------------------------------------------------------
# # Map test
# mapTest = [[0, 0, 0],
#            [0, "X", 0],
#            [0, 0, 0],
#            [0, 0, 0]]
# mapLabelTest = [[0, 0, 0],
#                 [0, "dng", 0],
#                 [0, 0, 0],
#                 [0, 0, "ext"]]

# printAsciiMapBig(mapTest, 2, mapLabelTest)
# # printAsciiSquare(3, 0, 0)