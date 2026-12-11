# incomplet, construieste stringuri
# dat de AI, trebuie corectat

n = 4

for row in range(n):
    line = ''.join(str(n - column) for column in range(row))
    line += str(n - row) * (n - row)
    print(line)
