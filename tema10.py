###
# EXERCICIS - Fitxers TXT
# Treballa amb rutes rebudes per paràmetre i encoding="utf-8".
# Fes les proves dins de TemporaryDirectory per conservar les dades existents.
###

# Exercici 1 - Bàsic - Desar un missatge
# Implementa desar_missatge(ruta, missatge) i llegir_missatge(ruta).
# Escriu tot el missatge amb mode w i recupera'l amb read().
# Entrada de prova, "Sensor de tensió actiu\n".
# llegir_missatge ha de retornar el mateix text amb el salt final.
# Cas límit, el missatge "" es recupera com "".
missatge_inicial = "Sensor de tensió actiu\n"

# Exercici 2 - Bàsic - Comptar lectures
# Implementa comptar_lectures(ruta). Compta les línies que no queden buides
# després d'aplicar strip(), sense convertir-les a nombres.
# Contingut inicial, "20.0\n\n21.5\n   \n". Resultat esperat, 2.
# Un fitxer buit ha de donar 0. Si falta, propaga FileNotFoundError.
contingut_registre = "20.0\n\n21.5\n   \n"

# Exercici 3 - Intermedi - Recuperar valors vàlids
# Implementa llegir_valides(ruta). Converteix cada línia no buida amb float.
# Si una línia genera ValueError, ignora-la i continua amb la següent.
# El contracte d'aquest exercici només inclou decimals finits o text invàlid.
# Entrada, "20.0\nerror\n\n22.0\n". Sortida, [20.0, 22.0].
# Cas límit, totes les línies invàlides o buides han de retornar [].
contingut_amb_error = "20.0\nerror\n\n22.0\n"

# Exercici 4 - Repte opcional - Registre acumulatiu
# Implementa afegir_esdeveniment(ruta, missatge) amb mode a.
# Cada crida afegeix el missatge i un salt de línia.
# Precondició, el missatge rebut no conté salts de línia.
# Amb un fitxer inicialment absent i les crides amb "Inici" i "Aturada",
# la lectura completa ha de donar "Inici\nAturada\n".
# Repetir "Inici" ha d'afegir una tercera línia, conservant les dues anteriors.
esdeveniments = ["Inici", "Aturada"]

# Exercici 5 - Intermedi - Filtrar temperatures
# Implementa filtrar_temperatures(ruta_origen, ruta_desti, llindar).
# Llegeix les temperatures de ruta_origen i desa a ruta_desti només les que
# siguin iguals o superiors al llindar, una per línia i amb un decimal.
# Entrada, "18.5\n25.7\n27.3\n20.5\n" i llindar 25.0.
# La lectura del fitxer de destí ha de donar [25.7, 27.3].
# Si cap temperatura supera el llindar, el fitxer de destí ha d'existir buit.
temperatures_per_filtrar = "18.5\n25.7\n27.3\n20.5\n"
llindar_temperatures = 25.0

# Exercici 6 - Intermedi - Crear un resum d'un fitxer
# Implementa crear_resum(ruta_origen, ruta_resum).
# Llegeix temperatures i escriu un resum amb aquest format exacte:
# "Nombre de lectures: 4\nMínima: 18.5 °C\nMàxima: 27.3 °C\nMitjana: 23.0 °C\n"
# Entrada, "18.5\n25.7\n27.3\n20.5\n". Arrodoneix la mitjana a un decimal.
# El fitxer buit ha de produir només:
# "Nombre de lectures: 0\nNo hi ha dades per resumir.\n"


###
# EXERCICIS - CSV
# Utilitza csv, UTF-8, newline="" i una carpeta temporal per a les proves.
###

# Exercici 1 - Bàsic - Taula de tensions
# Implementa desar_tensions(ruta, tensions) amb csv.writer.
# Escriu la capçalera ["sensor", "volts"] i les files rebudes.
# Amb les dades següents, csv.reader ha de recuperar
# [["sensor", "volts"], ["V1", "3.3"], ["V2", "5.0"]].
# Una llista buida ha de produir només la capçalera.
tensions = [("V1", 3.3), ("V2", 5.0)]

# Exercici 2 - Bàsic - Selecció per llindar
# Implementa sensors_en_alerta(ruta, llindar) amb csv.DictReader.
# El CSV d'entrada té la capçalera sensor,valor,unitat i valors finits vàlids.
# Retorna els noms amb valor >= llindar, conservant l'ordre del fitxer.
# Amb les lectures següents i llindar 25.0 s'espera ["T2", "T3"].
# Amb només capçalera s'espera []. El valor igual al llindar s'inclou.
lectures = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T2", "valor": 25.0, "unitat": "°C"},
    {"sensor": "T3", "valor": 26.0, "unitat": "°C"},
]

# Exercici 3 - Intermedi - Anada i tornada
# Implementa desar_lectures(ruta, lectures) i recuperar_lectures(ruta).
# Fes servir DictWriter/DictReader i la capçalera sensor,valor,unitat.
# Les entrades són diccionaris vàlids i els valors recuperats han de ser float.
# La llista següent s'ha de recuperar igual, incloent-hi la coma del nom.
# Una llista buida s'ha de recuperar com [], amb capçalera al fitxer.
lectures_amb_coma = [
    {"sensor": "Sala, nord", "valor": 19.5, "unitat": "°C"},
]

# Exercici 4 - Repte opcional - Capçalera incorrecta
# Implementa llegir_amb_capcalera_validada(ruta).
# Exigeix exactament sensor,valor,unitat en aquest ordre.
# Si falta la capçalera o és diferent, genera ValueError.
# Amb capçalera correcta, retorna una llista de diccionaris amb valor float.
# Per simplificar, les files posteriors a la capçalera són completes i vàlides.
# Entrada "nom,valor\nT1,20\n" genera ValueError.
# Entrada "sensor,valor,unitat\n" retorna []. Fitxer buit genera ValueError.
capcalera_incorrecta = "nom,valor\nT1,20\n"

###
# EXERCICIS - JSON
# Fes servir json i fitxers temporals amb codificació UTF-8.
###

# Exercici 1 - Bàsic - Configuració d'un dispositiu
# Implementa desar_configuracio(ruta, configuracio) i llegir_configuracio(ruta)
# amb json.dump i json.load. Fes servir ensure_ascii=False per als accents.
# El diccionari següent s'ha de recuperar igual, incloent-hi True com a bool.
# Cas límit, {} es recupera com {}.
configuracio = {"dispositiu": "Estació UAB", "actiu": True, "periode_s": 5}

# Exercici 2 - Bàsic - Mitjana d'un històric
# Implementa mitjana_historic(ruta). El JSON conté una llista de diccionaris
# vàlids amb sensor, valor i unitat, tots de temperatura i amb valors finits.
# Retorna la mitjana dels camps valor. Amb aquestes lectures s'espera 21.0.
# Amb [] s'espera None. Prepara el fitxer amb json.dump abans de llegir-lo.
historic = [
    {"sensor": "T1", "valor": 20.0, "unitat": "°C"},
    {"sensor": "T1", "valor": 22.0, "unitat": "°C"},
]

# Exercici 3 - Intermedi - Detectar JSON malmès
# Implementa carregar_o_informar(ruta). Retorna les dades si json.load té èxit.
# Si el fitxer falta, imprimeix "Fitxer absent" i retorna None.
# Si el JSON és invàlid, imprimeix "JSON invàlid" i retorna None.
# Casos de prova, fitxer absent, text '{"actiu":' i text '{"actiu": true}'.
# L'últim cas retorna {"actiu": True}. Un JSON null retorna None sense avís.
text_incomplet = '{"actiu":'

# Exercici 4 - Repte opcional - Històric de sensors
# Implementa afegir_lectura(ruta, lectura). Si el fitxer falta, parteix de [].
# Si existeix, recupera la llista, afegeix-hi la lectura i desa-la de nou.
# Precondició, fitxer existent amb una llista JSON vàlida i lectures vàlides.
# Després de dues crides, el fitxer ha de contenir aquestes dues lectures
# en el mateix ordre. La tercera crida amb la primera lectura ha d'afegir-la
# de nou. Conserva l'històric anterior. json.JSONDecodeError s'ha de propagar.
# Aquest exercici s'executa en un únic procés i sense escriptors simultanis.
lectures_noves = [
    {"sensor": "H1", "valor": 45.0, "unitat": "%"},
    {"sensor": "H1", "valor": 46.0, "unitat": "%"},
]