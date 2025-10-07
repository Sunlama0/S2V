print("Bonjour")

#typage dynamique
i = 10
print(id(i))
i = 20
print(id(i))
i = "bonjour"
print(id(i))

print("type de i : " , type(i))

b = True
print("type de b : " , type(b))

f = 1.1
print("type de f : " , type(f))


ii = 0.0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001
print("type de ii : " , type(ii))

char = 'c'
print("type de char : " , type(char))

i=1
#ternaire = char == 'c' ? True : False
ternaire = "pair" if i%2==0 else "impair"
print (ternaire)

print(True and False)
print(True or False)
print(True and not True)

print(2 != 4)
print(2 == 4)

#structures conditionnelles
if(2>1):
    print("2>1")
elif(2<1): #dead code
    print("2<1")
else:
    print("NON")

s= 1111111

match s :
    case 1111111 : print(s)
    case 2 : print(s)
    case _ : print("default")


#boucles
i = 3
for j in range(3):
    print("Coucou ", j)

print(j)

while True:
    print("TRUE")
    break

i = 0

while i<5:
    i += 1
    print("While : " , i)


#Collections liste, dictionnaire, tuple

#liste : mutable, indexable, non-typé
listeInt = [2, 3, 4]
print(listeInt)
listeInt.append(5)
print(listeInt)
listeInt.append("BONJOUR")
print(listeInt)
listeInt.append(listeInt)
print(listeInt)
print(listeInt[5])

try :
    print(listeInt[6])
except IndexError as e:
    print(e)

#Dictionnaire mutable, key unique
dict = {"key" : "Value", "Key2" : "Value2"}
dict.update({"Key2" : "value3"})
#dict.update({listeInt : True})
dict.update({True : True})
a = "a"
dict.update({a : "A"})
a="B"
print(dict)

#Tuples indexé, immutable
tuple1 = (1, 2,"3")
#tuple1[1]=5
print(tuple1)

