# Variant 2 Jänesed 
# 1. Harjutus Jäneste joonistamine 

jänesed = int(input("Mitu jänest soovite joonistada? "))
while jänesed < 1 or jänesed > 9:
    print("Jäneste arv peab olema 1 ja 9 vahel.")
    jänesed = int(input("Mitu jänest soovite joonistada?"))
print("(\_/)  " * jänesed)
print("(o o)  " * jänesed)
print("/ | \* " * jänesed)