""" 
    Se citește un număr natural n, apoi o succesiune 
    de n valori întregi reprezentând temperaturile înregistrate la
    o stație meteorologică pe parcursul a n zile consecutive. 
    Scrie un program care să determine numărul maxim de zile
    consecutive pentru care temperaturile au fost negative.
"""


n = int(input("numar de zile: "))
counter = 0
max_zile = 0

while n > 0:
    temp = int(input("temperatura = "))
    if temp < 0:
        counter += 1
    n -= 1

print(f"Numar de zile consecutive cu temperaturi negative = {counter}")

'''
    # in varianta cu for nu mai modificam n
for _ in range(n):
    temp = int(input("temperatura = "))
    if temp < 0:
        counter += 1

print(f"Numar de zile consecutive cu temperaturi negative = {counter}")
'''