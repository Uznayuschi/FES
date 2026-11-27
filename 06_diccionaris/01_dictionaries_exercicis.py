###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.

estudiant = {nom : "Alexandr", "edat" : 20, "assignatures" : ["Fonaments d'Informàtica", "Física", "Llatí"]}
print(estudiant)

print('\n')

# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.

estudiant["edat"] = 21
print(f"Assignatura: %s.\n" %(estudiant["assignatures"][1]))


# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.

estudiant["grau"] = "Matematiques"
del estudiant["edat"]
print(estudiant)

print('\n')

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.

print("nom" in estudiant)
print("email" in estudiant)

print('\n')

# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".

for w in estudiant.items():
    print(w)

print('\n')
    

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.

paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
recompte = {w : paraules.count(w) for w in paraules}
          
print(f"paraules - {paraules}")
print(f"recompte - {recompte}\n")
