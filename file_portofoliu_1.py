with open("elevi.in", "r") as f_read:
    # convertim la int. Se poate si cu stringuri
    # numbers este o lista de int (list)
    numbers = [int(value) for value in f_read.read().split()]


# functia sort merge si cu lista de stringuri
numbers.sort()

with open("elevi.out", "w") as f_write:
    # construim un string din numbers cu separator " "
    # functia map este un iterator (bucla) pentru numbers. Transforma fiecare element in str
    f_write.write(" ".join(map(str, numbers)))