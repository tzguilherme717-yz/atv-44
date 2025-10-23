# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.


mult = int(input("Digite o número e veja sua tabuada de 1 a 10: "))
for i in range(1,11):
    print(f"{mult} x {i} = {mult*i}")