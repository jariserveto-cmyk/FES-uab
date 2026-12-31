###
# EXERCICIS (while)
###

# Exercici 1: Compte enrere
# Imprimeix els números del 10 a l'1 fent servir un bucle while.
comptador = 10 
while comptador > 0:
    print(comptador)
    comptador -= 1

# Exercici 2: Suma de números parells (while)
# Calcula la suma dels números parells entre 1 i 20 (inclosos) fent servir un bucle while.
comptador = 0
suma = 0 
while comptador < 21:
    comptador += 1 
    if comptador%2 !=0:
        continue
    suma += comptador
print(suma)

# Exercici 3: Factorial d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Calcula el seu factorial fent servir un bucle while.
# El factorial d'un número enter positiu és el producte de tots els números de l'1 fins a aquest número. Per exemple, el factorial de 5
# 5! = 5 x 4 x 3 x 2 x 1 = 120.
factorial = 1
valor = int(input('Entra una valor enter positiu:'))
while valor > 0:
    factorial = factorial * valor
    valor -= 1
print(factorial)

 
# Exercici 4: Validació de contrasenya
# Demana a l'usuari que introdueixi una contrasenya.
# La contrasenya ha de tenir almenys 8 caràcters.
# Fes servir un bucle while per continuar demanant la contrasenya fins que compleixi els requisits.
# Si la contrasenya és vàlida, imprimeix "Contrasenya vàlida".
contrasenya = input('Introdueix una contrasenya:')
longitud = len(contrasenya)
while longitud < 8:
    print('La contrasenya ha de tenir minim 8 caracters')
    contrasenya = input('Introdueix una nova contrasenya:')
    longitud = len(contrasenya)
print('Contrasenya valida')       
# Exercici 5: Taula de multiplicar
# Demana a l'usuari que introdueixi un número.
# Imprimeix la taula de multiplicar d'aquest número (de l'1 al 10) fent servir un bucle while.
numero = int(input('Introdueix un numero:'))
comptador = 1
while comptador <11:
    taula = comptador * numero 
    print(f"{numero} x {comptador} = {taula}")
    comptador += 1

# Exercici 6: Números primers fins a N
# Demana a l'usuari que introdueixi un número enter positiu N.
# Imprimeix tots els números primers menors o iguals que N fent servir un bucle while.
# Un número és primer si només és divisible per 1 i per ell mateix.
#numero = int(input('Introdueix un numero enter positiu:'))
#while numero > 0:
    #if 
 

# Exercici 7: Suma fins al zero
# Demana a l'usuari que introdueixi números enters.
# Ves sumant els números introduïts fins que l'usuari introdueixi el 0.
# Al final, imprimeix la suma total. El 0 només serveix per acabar i no s'ha de sumar.
suma =0
while True:
    numero = int(input('Introdueix un numero:'))
    if numero == 0:
        break
    else:
        suma += numero
print(suma)
# Exercici 8: Comptar les xifres d'un número
# Demana a l'usuari que introdueixi un número enter positiu.
# Comptabilitza quantes xifres té fent servir un bucle while.
# Finalment, imprimeix el nombre de xifres.
numero = int(input('Introdueix un numero:'))
comptador = 0
while numero >0:
    numero //= 10
    comptador += 1
print(comptador)
# Exercici 9: Seqüència de Fibonacci
# Demana a l'usuari quants termes de la seqüència de Fibonacci vol veure.
# Imprimeix aquest nombre de termes fent servir un bucle while.
# La seqüència comença per 0 i 1; cada terme següent és la suma dels dos anteriors.
fibonacci = int(input('Quants nombres de finonaci vols veure'))
comptador = 0
anterior = 0
seguent = 1
while comptador <= fibonacci:
    print(anterior)
    suma = anterior + seguent
    seguent = suma
    anterior = seguent
    comptador +=1


# Exercici 10: Joc d'endevinar el número
# El número secret és el 7.
# Demana a l'usuari que provi d'endevinar-lo i continua demanant números amb un bucle while
# fins que l'encerti.
# Després de cada intent incorrecte, indica si el número secret és més gran o més petit.
num_sercret = 7
num_usuari = int(input('Entra un numero i intenta endevinar el num secret'))
while num_sercret != num_usuari:
    print('Torna-ho a intentar')
    num_usuari = int(input('Entra un numero i intenta endevinar el num secret'))
    if num_sercret == num_usuari:
        print('Has encertat')





###
# EXERCICIS (for)
###

# Exercici 1: Imprimir números parells
# Imprimeix tots els números parells del 2 al 20 (inclosos) fent servir un bucle for.
num = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
for i in num:
    if i%2==0:
       print(i) 
    else:
        continue   


# Exercici 2: Calcular la mitjana d'una llista
# Donada la llista de números següent:
numeros = [10, 20, 30, 40, 50]
suma = 0 
# Calcula la mitjana dels números fent servir un bucle for.
for numero in numeros:
    suma += numero
mitjana = suma/len(numeros)
print(mitjana)


# Exercici 3: Buscar el màxim d'una llista
# Donada la llista de números següent:
numeros = [15, 5, 25, 10, 20]
maxim = numeros[0]
# Troba el número màxim de la llista fent servir un bucle for.
for numero in numeros:
    if numero > maxim:
        maxim = numero
print(maxim)        
     

# Exercici 4: Filtrar cadenes per longitud
# Donada la llista de paraules següent:
paraules = ["casa", "arbre", "sol", "elefant", "lluna"]
# Crea una llista nova que contingui només les paraules amb més de 5 lletres
# fent servir un bucle for i list comprehension.
paraules_llarges=[paraula for paraula in paraules if len(paraula)>5]
print(paraules_llarges)

# Exercici 5: Comptar paraules que comencen per una lletra
# Donada la llista de paraules següent:
paraules = ["casa", "arbre", "sol", "elefant", "lluna", "cotxe"]
# Demana a l'usuari que introdueixi una lletra.
# Compta quantes paraules de la llista comencen per aquesta lletra (sense diferenciar majúscules/minúscules).
lletra = input('Introdueix una lletra').lower()
comptador = 0
for paraula in paraules:
    if paraula.startswith(lletra):
        comptador += 1
print(comptador) 



# Exercici 6: Mesures de tensió d'un sensor
# Durant una prova s'han registrat les tensions següents (en volts):
tensions = [4.8, 5.0, 5.1, 4.9, 5.2]
# Fent servir un bucle for, calcula la tensió mitjana i imprimeix-la.
suma = 0
for tensio in tensions:
    suma += tensio
mitjana = suma/len(tensions)

# Exercici 7: Corrent en resistències
# En un circuit s'aplica una tensió de 12 V a aquestes resistències:
resistencies = [100, 220, 470, 1000]
tensio = 12
# Fent servir la llei d'Ohm (I = V / R) i un bucle for, calcula i imprimeix
# el corrent que circula per cada resistència, en ampers.
for resistencia in resistencies:
    intensitat = tensio/resistencia
    print(intensitat)


# Exercici 8: Mostres que superen el llindar de soroll
# Un receptor ha mesurat aquests nivells de soroll (en dBm):
nivells_soroll = [-92, -85, -78, -95, -81, -88]
# Compta, amb un bucle for, quantes mostres superen el llindar de -80 dBm
# (és a dir, tenen un valor més gran que -80) i imprimeix el resultat.
llindar = -80
comptador = 0
for soroll in nivells_soroll:
    if soroll>llindar:
        comptador +=1
print(comptador)



# Exercici 9: Càlcul de la taxa d'error de bits
# Compara els bits transmesos i rebuts:
bits_transmesos = [1, 0, 1, 1, 0, 0, 1, 0]
bits_rebuts =     [1, 0, 0, 1, 0, 1, 1, 0]
# Fent servir un bucle for i els índexs de les llistes, compta quants bits
# són diferents. Calcula i imprimeix la taxa d'error (bits diferents / total de bits).


# Exercici 10: Període d'un senyal
# Donades les freqüències següents, en hertzs:
frequencies = [50, 100, 500, 1000]
# Fent servir un bucle for, calcula el període de cada senyal amb la fórmula
# T = 1 / f i imprimeix cada freqüència amb el seu període en segons.
for frequencia in frequencies:
    periode = 1/frequencia
    print(periode,frequencia)
