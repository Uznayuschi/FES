# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltimaciutat.

Ciutats = ("Barcelona", "Paris", "Budapesht", "Gdansk", "Tver")
print(Ciutats[0], Ciutats[2], Ciutats[-2], '\n')

# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.

M = tuple([n % 4 for n in range(0, 36)])
print(f" M = {M}")
print(f" El número de vegades que 3 apareix a M :{M.count(3)}\n")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.

def sort(T):
    return tuple(sorted(T))

print(f" sort(M) = {sort(M)}\n")

