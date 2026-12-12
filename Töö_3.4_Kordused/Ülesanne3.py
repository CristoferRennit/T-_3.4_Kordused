# Variant 2 Jänesed 
# 3. Harjutus Arvu arvamsi mäng

import random 
õige_arv = random.randint(0, 100)
katsed = 0
while katsed < 10:
    pakkumine = int(input("Leia õige arv vahemikus 0 kuni 100: "))
    katsed += 1 
    if pakkumine == õige_arv:
        print("PALLJU ÕNNE!!! Teie pakkumine on õige.")
        break
    elif pakkumine < õige_arv:
        print("Teie pakkumine on väiksem kui õige arv.")
    elif pakkumine > õige_arv:
        print("Teie pakkumine on suurem kui õige arv.")
    if katsed == 10 and pakkumine != õige_arv:
        print("Mäng on läbi te ei leidnud õige arvu, õige arv on:", õige_arv)