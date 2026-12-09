"""
   *
  ***
 *****
*******
"""
n = 4
no = 1
spatii = n

for _ in range(n):
    print("." * (spatii-1), "@" * no)
    no += 2
    spatii -= 1
