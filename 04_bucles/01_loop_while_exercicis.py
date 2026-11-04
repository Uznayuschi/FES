###
# EXERCICIS (while)
###

# Exercici 1: Compte enrere
# Imprimeix els números del 10 a l'1 fent servir un bucle while.

n = 1
while n <= 10:
    print(n)
    n += 1

print('\n')

# Exercici 2: Suma de números parells (while)
# Calcula la suma dels números parells entre 1 i 20 (inclosos) fent servir un bucle while.

n = 0
s = 0
while n <= 20:
    s += n
    n += 2

print(s, '\n')

# Exercici 3: Factorial d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Calcula el seu factorial fent servir un bucle while.
# El factorial d'un número enter positiu és el producte de tots els números de l'1 fins a aquest número. Per exemple, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.

n = int(input('Dona un número enter positiu: '))
f = 1
while n > 0:
    f *= n
    n -= 1

print(f, '\n')

# Exercici 4: Validació de contrasenya
# Demana a l'usuari que introdueixi una contrasenya.
# La contrasenya ha de tenir almenys 8 caràcters.
# Fes servir un bucle while per continuar demanant la contrasenya fins que compleixi els requisits.
# Si la contrasenya és vàlida, imprimeix "Contrasenya vàlida".

c = []
while len(c) < 8:
    c = input("Introdueix una contrasenya; ha de tenir 8 o més caracters: ")

print("Contrasenya valida.\n")

# Exercici 5: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle while.

i = float(input('Introdueix un número: '))
n = 1
while n <= 10:
    print(f" %3.0f * %2d = %3.0f\n" % (i, n, i * n))
    n += 1

    
# Exercici 6: Números primers fins a N
# Demana a l'usuari que introdueixi un número enter positiu N.
# Imprimeix tots els números primers menors o iguals que N fent servir un bucle while.
# Un número és primer si només és divisible per 1 i per ell mateix.

N = int(input("Un número enter positiu: "))
p = [2]
i = 2
k = 0
while i <= N:
    if p[k] <= i//2:
        if i % p[k] == 0:
            i += 1
            k = 0
        else:
            k += 1
    else:
        p.append(i)
        print(i)
        i += 1
        k = 0 
        


# Exercici 7: Suma fins al zero
# Demana a l'usuari que introdueixi números enters.
# Ves sumant els números introduïts fins que l'usuari introdueixi el 0.
# Al final, imprimeix la suma total. El 0 només serveix per acabar i no s'ha de sumar.

a = 1
s = -1
while a != 0:
    s += a
    a = int(input("Número enter: "))

print(f"Suma: {s}.\n")

# Exercici 8: Comptar les xifres d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Comptabilitza quantes xifres té fent servir un bucle while.
# Finalment, imprimeix el nombre de xifres.

#n = len(input("Número enter positiu: "))
#print(f"Té {n} xifres.\n") 

n = int(input("Número enter positiu: "))
m = 0
if n == 0: m = 1 
while n > 0:
    m += 1
    n //= 10

print(f"Té m = {m} xifres.\n")

# Exercici 9: Seqüència de Fibonacci
# Demana a l'usuari quants termes de la seqüència de Fibonacci vol veure.
# Imprimeix aquest nombre de termes fent servir un bucle while.
# La seqüència comença per 0 i 1; cada terme següent és la suma dels dos anteriors.

N = int(input("Entra la quantitat de membres a la seqüencia: "))
f0 = 0
f1 = 1
k = 0
while k < N:
    print(f1)
    f0, f1 = f1, (f0 + f1)
    k += 1

# Exercici 10: Joc d'endevinar el número
# El número secret és el 7.
# Demana a l'usuari que provi d'endevinar-lo i continua demanant números amb un bucle while
# fins que l'encerti.
# Després de cada intent incorrecte, indica si el número secret és més gran o més petit.

secret = 7
n = 0
while n != secret:
    n = int(input("Entra el número: "))
    if n < secret:
        print("El número secret és més gran.\n")
    if n > secret:
        print("El número secret és més petit.\n")

print("Has endevinat el número secret!\n")
