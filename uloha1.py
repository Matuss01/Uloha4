# ============================================================================
# CVIČENIA NA PRECVIČENIE STRINGOV V PYTHONE
# ============================================================================

# ============================================================================
# PRÍKLAD 1: Základné operácie so stringmi
# ============================================================================
"""
Vytvorte string s vašim menom a priezviskom.
Vypíšte ho veľkými písmenami, malými písmenami a s prvým veľkým písmenom.
"""

# Vaše riešenie:
text = input("Zadaj meno: ")
male = text.lower()
velke = text.upper()
prve_velke = text.capitalize()

print("Malými písmenami:", male)
print("Veľkými písmenami:", velke)
print("Prvé písmeno veľké:", prve_velke)


# ============================================================================
# PRÍKLAD 2: Zisťovanie dĺžky a počítanie znakov
# ============================================================================
"""
Máte vetu: "Python je skvelý programovací jazyk"
Zistite dĺžku vety a koľkokrát sa v nej vyskytuje písmeno 'a'.
Výsledky vypíšte vo formáte: "Dĺžka: X, Počet 'a': Y"
"""

# Vaše riešenie:
veta = "Python je skvelý programovací jazyk"
dlžka=len(veta)
počet=veta.count('a')
print("Dĺžka:", dlžka)
print("Počet 'a':", počet)



# ============================================================================
# PRÍKLAD 3: Hľadanie a nahrádzanie
# ============================================================================
"""
Máte string: "Učím sa Java. Java je záživná."
Nahraďte všetky výskyty "Java" slovom "Python".
Vypíšte pôvodný aj nový text.
"""

# Vaše riešenie:
text = "Učím sa Java. Java je záživná."
nahradený=text.replace("Java", "Phyton")
print(text)
print(nahradený)



# ============================================================================
# PRÍKLAD 4: Rozdeľovanie stringov
# ============================================================================
"""
Máte email: "jan.novak@example.com"
Rozdeľte ho na používateľské meno a doménu pomocou split().
Vypíšte vo formáte: "Používateľ: XXX, Doména: YYY"
"""

# Vaše riešenie:
email = "jan.novak@example.com"
použivatel= email.split("@")
print("Používateľ:",použivatel[0])
print("Doména:",použivatel[1])
# ============================================================================
# PRÍKLAD 5: Práca s medzerami
# ============================================================================
"""
Máte string: "   Python   "
Odstráňte medzery na začiatku, na konci a na oboch stranách.
Vypíšte všetky tri varianty (každú v apostrofoch aby boli vidieť medzery).
"""

# Vaše riešenie:
text = "   Python   "
bezzaciatku=text.lstrip()
bezkoncu=text.rstrip()
bezobocho=text.strip()
print('Vpredu odstránené:', f"'{bezzaciatku}'")
print('Vzadu odstránené:', f"'{bezkoncu}'")
print('Obojstranne odstránené:', f"'{bezobocho}'")



# ============================================================================
# PRÍKLAD 6: Overovanie obsahu stringu
# ============================================================================
"""
Napíšte program, ktorý overí, či string obsahuje iba číslice.
Otestujte na týchto stringoch: "12345", "123abc", "3.14"
Pre každý vypíšte, či je číselný alebo nie.
"""

# Vaše riešenie:
test1 = "12345"
test2 = "123abc"
test3 = "3.14"
test12=test1.isnumeric()
if test1.isnumeric():
    print(test1,"je číselný")
    if test2.isnumeric():
        print(test2,"je číselný")
    else:
        print(test2,"nie je číselny")
        if test3.isnumeric():
            print(test3,"je číselný")
        else:
            print(test3,"nie je číselny")
else:
    print(test1,"nie je číselny")



# ============================================================================
# PRÍKLAD 7: Spájanie stringov
# ============================================================================
"""
Máte zoznam slov: ["Python", "je", "super"]
Spojte ich do jednej vety pomocou join() (oddelené medzerami).
Bonus: Spojte ich aj pomocou pomlčky "-".
"""

# Vaše riešenie:
slova = ["Python", "je", "super"]
spoj=" - ".join(slova)
bonus=" ".join(slova)
print( spoj)
print( bonus)



# ============================================================================
# PRÍKLAD 8: Hľadanie pozície podreťazca
# ============================================================================
"""
V stringu "Programovanie v Pythone je zábavné"
Nájdite pozíciu slova "Python" pomocou find() a index().
Vypíšte obe pozície.
Bonus: Skúste nájsť slovo "Java" pomocou find() - čo sa stane?
"""

# Vaše riešenie:
text = "Programovanie v Pythone je zábavné"
pozicia1 = text.find("Python")
bonus = text.find("Java")
print( pozicia1, bonus)



# ============================================================================
# PRÍKLAD 9: Kontrola začiatku a konca stringu
# ============================================================================
"""
Máte názov súboru: "dokument.pdf"
Skontrolujte, či sa končí príponou .pdf.
Skontrolujte, či sa začína slovom "dokument".
Vypíšte výsledky oboch kontrol.
"""

# Vaše riešenie:
nazov = "dokument.pdf"
rozdel=nazov.split(".")
if rozdel[0]=="dokument":
    print("rovná sa")
    if rozdel[1]=="pdf":
        print("rovná sa")
    else:
        print("nerovná sa")
else:
    print("nerovná sa")



# ============================================================================
# PRÍKLAD 10: Formátovanie stringov
# ============================================================================
"""
Vytvorte vizitku s týmito údajmi:
Meno: "Anna Kováčová", Vek: 25, Mesto: "Bratislava"

Použijte f-stringy na vytvorenie pekne formátovaného výstupu.
Vizitka by mala vyzerať takto:

========================================
Meno: Anna Kováčová
Vek: 25 rokov
Mesto: Bratislava
========================================
"""

# Vaše riešenie:
meno = "Anna Kováčová"
vek = 25
mesto = "Bratislava"
print("========================================")
print(f"Meno: {meno}")
print(f"Vek: {vek} rokov")
print(f"Mesto: {mesto}")
print("========================================")



# ============================================================================
# KONIEC CVIČENÍ
# ============================================================================
print("\n" + "="*50)
print("Všetky cvičenia dokončené!")
print("="*50)
