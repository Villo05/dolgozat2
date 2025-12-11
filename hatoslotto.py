from Lotto import Lotto

lotto_szamok=[]

def beolvasas():
    b = open ("huzasok.txt", "r", encoding="UTF-8")
    b.readline()
    sorok=b.readlines()
    print(sorok)
    print(type(sorok))
    b.close

    i=0
    while i<len(sorok):
        sorok=sorok[i].strip().split(";")
        lotto=Lotto(sorok[0],sorok[1],int(sorok[2]),sorok[3],sorok[4])
        lotto_szamok.append()
        i+=1
