



def elso ():
    print(f'I/A,B')
    nap=input(f'\tHét napja: ')
    ora=input(f'\tÓra neve: ')
    ertekeles=input(f'\tÉrtékelés (0-5): ')
    if ertekeles>=[0,5]:
        print(f'5 pont feletti értékelés nem elfogadható!')
    elif ertekeles<=[0,5]:
        print(f'Az értékelés nem elfogadható!')
    else:
        print(f'Köszönjük az értékelést!')

    print(f'Köszönjük az értékelést!')
    print(f'Ősszefoglaló: {nap}, {ora}, {ertekeles}')

