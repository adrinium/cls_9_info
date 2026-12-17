# algoritmul lui Euclid

deimpartit = int(input('deimpartit = '))
impartitor = int(input('impartitor = '))
rest = 0

if impartitor == 0:
    print("fara solutie")
else:
    while impartitor:
        rest = deimpartit % impartitor
        deimpartit = impartitor
        impartitor = rest

    print(f"cmmmdc = ", deimpartit)
