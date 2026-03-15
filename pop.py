print('list du products')

products = []


def ajouter_prd():
    nom = input('entre nom product: ')
    quantity = int(input('entre nombre quantity: '))
    prix = float(input('entre le prix: '))

    product = {
    'nom':nom,
    'quantity':quantity,
    'prix':prix
    }

    products.append(product)
    print('bien ajouter')

def afficher_prd():
    if len(products) == 0:
        print('aucun product')
    else:
        for i,p in enumerate(products,1):
            print(f'{i}-Nom: {p['nom']}, Quantity: {p['quantity']}, Prix: {p['prix']} dh')

def supprimer_prd():
    afficher_prd()
    if len(products) == 0:
        return
    while True:
        choix = int(input('entre choix supprimer du product: '))
        if 0 < choix <= len(products):
            products.pop(choix-1)
            print('bien supprimer')
            break
        else:
            print('invalid encore fois ')

while True:
    option = input('choisir 1:ajouter 2:afficher 3:supprimer 4:quitter: ')

    if option == '1':
        ajouter_prd()
    elif option == '2':
        afficher_prd()
    elif option == '3':
        supprimer_prd()
    elif option == '4':
        break
    else:
        print('invalid le choix')


