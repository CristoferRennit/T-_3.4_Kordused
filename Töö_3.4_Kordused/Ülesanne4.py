# Variant 2 Jänesed 
# 4. Harjutus Arvude ümberpööramine

number = int(input("Palun sisestage number mida tahate ümberpöörata: "))
ümberpööratud = 0
while number > 0:
    viimane = number % 10
    ümberpööratud = ümberpööratud * 10 + viimane
    number = number // 10 
print("Sinu ümberpööratud number on: ", ümberpööratud)