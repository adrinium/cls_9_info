suma = 0
with open('date.txt', 'r') as f_read:
    for line in f_read:
        suma += int(line)
print(suma)

with open('date.txt', 'r') as f_read:
    for line in f_read:
        print(line, end='')