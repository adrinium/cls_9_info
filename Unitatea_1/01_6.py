# 1) Fie n o variabilă întreagă cu valoarea 32735. Evaluează expresia n%10+[n/10]%10+[n/100]%10
n = 32735
rezultat = n%10 + (n//10)%10 + (n//100)%10
print(f"1) {rezultat}")

# 2) Să considerăm a, b și c trei variabile întregi, având valorile 5, 7 și respectiv 8.
# Evaluează expresia a≤b and b<c or c%2=1
a = 5
b = 7
c = 8
print(f"2) {a<=b and b<c or c%2==1}")

# 3) Scrie o expresie care are valoarea True dacă și numai dacă valoarea memorată în variabila reală x este în
# intervalul [a,b] (a și b variabile reale)
expresie = 'x >= a AND x <= b'
print(f"3) {expresie}")

# 4) Scrie o expresie care are valoarea True dacă și numai dacă 
# numărul natural memorat în variabila x este par și are două cifre
expresie = 'x%2 == 0 AND (x >= 10 AND x <= 99)'
print(f"4) {expresie}")

# 5) Scrie o expresie logică care să aibă valoarea True 
# dacă și numai dacă valorile variabilelor a, b și c 
# sunt în ordine strict crescătoare
expresie = 'a < b and a < c and b < c'
print(f"5) {expresie}")