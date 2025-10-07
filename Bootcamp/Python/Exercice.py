# Exercice : Créer une liste de 10000 int random entre 0 1000. 
# Print la somme de tous les éléments

import random

numbers = []
somme = 0

for i in range (10000):
    n = random.randint(0, 10000)
    numbers.append(n)
    somme += n

print("La somme de tous les éléménts est : ", somme)

try:
    user_number = int(input("Entrez un chiffre entre 0 et 1000 : "))
    
    if 0 <= user_number <= 1000:
        if user_number in numbers:
            count = numbers.count(user_number)
            print(f"Le nombre {user_number} est présent dans la liste ({count} fois).")
        else:
            print(f"Le nombre {user_number} n'est pas présent dans la liste.")
    else:
        print("⚠️ Le nombre doit être compris entre 0 et 1000.")

except ValueError:
    print("Erreur : vous devez entrer un nombre entier valide.")