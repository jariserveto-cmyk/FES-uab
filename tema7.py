
# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
tupla_ciutats=["Barcelona","Madrid","Valencia","Bilbao","Sevilla"]
print(tupla_ciutats[1])
print(tupla_ciutats[-2])
# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
enters=(1,3,4,5,7,8,9)
print(enters.count(3))
# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar_tupla(tupla_numeros):
    return tuple(sorted(tupla_numeros))

numeros_desordenats = (9, 3, 7, 1, 5)
numeros_ordenats = ordenar_tupla(numeros_desordenats)
print("Tupla ordenada:", numeros_ordenats)