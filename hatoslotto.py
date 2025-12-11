from Lotto import Lotto


def beolvasas():
    lotto_szamok=[]

    b = open ("huzasok.txt", "r", encoding="UTF-8")
    b.readline()
    sorok=b.readlines()
    print(sorok)
    print(type(sorok))
    b.close()

    i=0
    while i<len(sorok):
        sor=sorok[i].strip().split("@")
        lotto=Lotto(sor[0],sor[1],sor[2],sor[3])
        lotto_szamok.append(lotto)
        i+=1
    return lotto_szamok

def huzasok_szama(lotto_szamok):
    print(f'III/A,B')
    print(f'\t A húzások száma: {len(lotto_szamok)}')

def szamok_atlaga(lotto_szamok):
    i=0
    sum=0
    db=0
    while i<len(lotto_szamok):
        if (lotto_szamok[i].het)==43:
            sum+=lotto_szamok[i].szam
            db+=1
    print(f'III/C')
    print(f'\t A 43. héten húzott számok átlaga: {sum/db}')
    i+=1

def legnagyobb(lotto_szamok):
    i=0
    max=0
 
    while i<len(lotto_szamok):
        if (lotto_szamok[i].szam)>lotto_szamok[max].szam:
            max=i
        i+=1

    print(f'III/D')
    print(f'\t Az első legnagyobb kihúzott szám értéke:{lotto_szamok[max].szam} ')

