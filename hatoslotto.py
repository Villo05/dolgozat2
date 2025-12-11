from Lotto import Lotto

lotto_szamok=[]

def beolvasas():
    b = open ("huzasok.txt", "r", encoding="UTF-8")
    b.readline()
    sorok=b.readlines()
    print(sorok)
    print(type(sorok))
    b.close()

    i=0
    while i<len(sorok):
        sorok=sorok[i].strip().split("@")
        hatoslotto=Lotto(sorok[0],sorok[1],sorok[2],sorok[3])
        lotto_szamok.append(sorok)
        i+=1


def harmadik(sorok):
    print(f'III/A,B')
    print(f'\t A húzások száma: {sorok}')
    print(f'III/C')
    print(f'\t A 43. héten húzott számok átlaga: ')
    
    print(f'III/D')
    print(f'\t Az első legnagyobb kihúzott szám értéke: ')

