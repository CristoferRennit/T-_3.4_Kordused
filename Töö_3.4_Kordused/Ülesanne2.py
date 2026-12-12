# Variant 2 Jänesed 
# 2. Harjutus Arvude liitmine 

L = int(input("Mis arvuni soovid arvutada? "))
summa = 0
for arv in range(0, L+1):
    if arv == 0:
        tehe = str(arv)
    else:
        tehe = tehe + " + " + str(arv)
    summa = summa + arv
print(tehe)
print("Arvude summa kokku on: ",summa)