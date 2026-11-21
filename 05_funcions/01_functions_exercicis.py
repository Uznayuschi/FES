###
# EXERCICIS (funcions)
###

# Exercici 1: Funció de salutació
# Crea una funció saludar_a(nom, salutacio="Hola") que imprimeixi la salutació seguida del nom.
# Prova-la amb i sense el segon argument.

def saludar_a(nom, salutacio = "Hola"):
    print(salutacio + ', ' + nom + '! ')

saludar_a("world", "Hello")
saludar_a("mon")

print('\n')

# Exercici 2: Parell o senar
# Crea una funció es_parell(numero) que retorni True si el número és parell i False si no ho és.

def es_parell(numero):
    return numero % 2 == 0

print(es_parell(3))

print('\n')

# Exercici 3: Mitjana d'una llista
# Crea una funció mitjana(numeros) que rebi una llista de números i en retorni la mitjana.
# Fes servir un bucle for.

def mitjana(numeros):
    m = 0
    for n in numeros:
        m += n

    m /= len(numeros)
    return m

a = [1, -1, 1, -1]
print('a=', a,'mitjana(a) =', mitjana(a))

print('\n')

# Exercici 4: Suma amb *args
# Crea una funció sumar_tot(*args) que retorni la suma de tots els números rebuts.
# Prova-la amb 2, 5 i 10 arguments.

def sumar_tot(*args):
    s = 0
    for n in args:
        s += n

    return s

print(sumar_tot(2, 2))
print(sumar_tot(1, 2, 3, 4, 5))
print(sumar_tot(1, -1, 1, -1, 1, -1, 1, -1, 1, -1))

print('\n')

# Exercici 5: Taula de multiplicar
# Crea una funció taula_multiplicar(numero, limit=10) que imprimeixi la taula de multiplicar
# del número fins al límit indicat, fent servir range().

def taula_multiplicar(numero, limit = 10):
    n = 0
    for i in range(1, limit + 1):
        n += numero
        print(f'%4d * %4d = %4d' % (numero, i , n))

taula_multiplicar(8)

print('\n')

# Exercici 6: Informació amb **kwargs
# Crea una funció mostrar_perfil(**kwargs) que imprimeixi cada parella clau: valor.
# Crida-la amb les dades d'un estudiant (nom, edat, grau).

def mostrar_perfil(**kwargs):
    for w in kwargs:
        print(f'{w} : {kwargs[w]}')

mostrar_perfil(nom = "Eduard", edat = 18, grau = "Enginyería informàtica")

print('\n')
 
# Exercici 7: Reconvertir exercicis anteriors
# Torna a l'exercici del factorial (while) i del màxim d'una llista (for)
# i converteix-los en funcions que retornin el resultat.

def fact(n):
    f = 1
    while n > 0:
        f *= n
        n -= 1

    return f

def max(l):
    m = l[0]
    for n in l:
        if n > m:
            m = n

    return m

a = 6
v = [1, -3, 9, 0]
print(f'fact({a}) = {fact(a)}')
print(f'max({v}) = {max(v)}')

print('\n')

# Exercici 8: Comptar vocals
# Crea una funció comptar_vocals(text) que rebi una cadena de text i retorni quantes vocals
# (a, e, i, o, u) conté. Ha de funcionar tant amb majúscules com amb minúscules.

def comptar_vocals(text):
    c = 0
    for a in text:
        if a.lower() in {'a', 'e', 'i', 'o', 'u'}:
            c += 1

    return c

text = 'Ones'
print(f"coptar_vocals('{text}') = {comptar_vocals(text)}\n\n")

# Exercici 9: Retorn múltiple (mínim i màxim)
# Crea una funció minim_i_maxim(numeros) que rebi una llista de números i retorni tant el valor
# mínim com el valor màxim alhora. Desempaqueta el resultat en dues variables.

def minim_i_maxim(numeros):
    m1 = m2 = numeros[0]
    for n in numeros:
        if n > m2:
            m2 = n
            
        elif n < m1:
            m1 = n

    return m1, m2

minim, maxim = minim_i_maxim([4, 1, 0, 1, 4])
print(f'[4, 1, 0, 1, 4,] mínim : {minim} màxim : {maxim}\n\n')
            

# Exercici 10: Palíndrom
# Crea una funció es_palindrom(text) que retorni True si una paraula es llegeix igual d'esquerra a dreta
# que de dreta a esquerra (ignorant majúscules i minúscules), i False en cas contrari.

def es_polindrom(text):
    l = -1
    for i in range(len(text)//2):
        if text[i].lower() != text[-i - 1].lower():
            return False

    return True

text = 'ala'
print(f"es_polindrom('{text}') = {es_polindrom(text)}\n\n")

