import random

# Fonction : créer et retourner une liste d'entiers aléatoires
def createAndReturnAIntList(size, max_range): 
    listToReturn = []
    for i in range(size):
        listToReturn.append(random.randint(0, max_range))
    return listToReturn


print("Bonjour")

# Typage dynamique
i = 10
print(id(i))
i = 20
print(id(i))
i = "bonjour"
print(id(i))
print("type de i :", type(i))

b = True
print("type de b :", type(b))

f = 1.1
print("type de f :", type(f))

ii = 0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001
print("type de ii :", type(ii))

char = 'c'
print("type de char :", type(char))

# Opérateur ternaire
i = 1
ternaire = "pair" if i % 2 == 0 else "impair"
print(ternaire)

print(True and False)
print(True or False)
print(True and not True)

print(2 != 4)
print(2 == 4)

# Structures conditionnelles
if 2 > 1:
    print("2>1")
elif 2 < 1:
    print("2<1")
else:
    print("NON")

# Match case (Python 3.10+)
s = 1111111
match s:
    case 1111111:
        print(s)
    case 2:
        print(s)
    case _:
        print("default")

# Boucles
for j in range(3):
    print("Coucou", j)

print(j)

while True:
    print("TRUE")
    break

i = 0
while i < 5:
    i += 1
    print("While :", i)

# Collections : liste, dictionnaire, tuple
listeInt = [2, 3, 4]
print(listeInt)
listeInt.append(5)
print(listeInt)
listeInt.append("BONJOUR")
print(listeInt)
listeInt.append(listeInt)
print(listeInt)
print(listeInt[5])

try:
    print(listeInt[6])
except IndexError as e:
    print("Erreur :", e)

# Dictionnaire
dict_ = {"key": "Value", "Key2": "Value2"}
dict_.update({"Key2": "value3"})
dict_.update({True: True})
a = "a"
dict_.update({a: "A"})
a = "B"
print(dict_)

# Tuple
tuple1 = (1, 2, "3")
print(tuple1)

# Créer une liste d'entiers aléatoires
l10000 = createAndReturnAIntList(10000, 1000)
count = sum(l10000)
print("La somme des éléments est :", count)

def getIntFromUser():
    try :
        searchedInt = int(input("Veuillez entrer un chiffre : "))
    except ValueError:
        print("Erreur de saisie, veuillez entrer un nombre entier.")
        return 0

def findIntInList(listToBeSearch, intToSearch):
    
    return(intToSearch in listToBeSearch)

print(findIntInList(createAndReturnAIntList(1000,10),
                    getIntFromUser()))