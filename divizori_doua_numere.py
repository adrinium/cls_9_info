'''
    gaseste divizorii comuni a doua numere
'''


a = int(input("introduceti un numar natural nenul a="))
b = int(input("introduceti un numar natural nenul b="))

if a < b:
    c = a
else:
    c = b

d = 2
while d <= c:
    if a % d == 0 and b % d == 0:
        print(d)
    d = d + 1
