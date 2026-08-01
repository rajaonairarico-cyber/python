#Version ameliorer de niveau1
print("Bonjour")
Nom = input("Quel est votre Nom ?")
print(f"Bonjour {Nom}")
#codition sur l'age
print("*** CODITION ***")
#utilisation try et except
try:
    Age = int(input("Quelle est votre age ?"))
    if Age < 0:
        print("l'age ne doit pas etre un negatif")
    elif Age < 18:
        print("Mineure")
    else:
        print("Major")
except ValueError:
    print("❌ Erreur: Veuillez entrer un nombre valide (ex: 25)")