# Variant 2 Jänesed 
# 5. Harjutus Täisarvu numbrite summa ja korrutis.

number = int(input("Palun sisestage arv: "))
summa = 0
korrutis = 1
summa_tehe = ""
korrutis_tehe = ""
while number > 0:
    viimane = number % 10
    summa = summa + viimane
    korrutis = korrutis * viimane
    if summa_tehe == "":
        summa_tehe = str(viimane)
        korrutis_tehe = str(viimane)
    else:
        summa_tehe = str(viimane) + " + " + summa_tehe
        korrutis_tehe = str(viimane) + " * " + korrutis_tehe
    number = number // 10
print("Numbri summa on: ", summa_tehe, "=", summa)
print("Numbri korrutis on: ", korrutis_tehe, "=", korrutis)