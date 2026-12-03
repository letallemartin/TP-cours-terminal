# def listeVide():
#     """Créer une liste vide"""
#     return []

# def estListeVide(L):
#     return len(L) == 0
#     """Tester si la liste est vide"""
#     ...
    
# def insererEnTete(L, x):
#     """Ajouter un élément x en tête de la liste L"""
#     L2 = (x, L)
#     return L2

# def supprimerTete(L):
#     """Supprimer la tête de la liste L et renvoyer cette tête"""
#     # Utilisez les exceptions pour gérer la liste vide !   
#     if len(L) == 0:
#         pass
#     else:
#         L2 = (L[1])
#         return L2
    
# def longueur(L):
#     if len(L) == 0:
#         return 0
#     else:
#         return 1 + longueur(L[1:])
    

# lst5 = ()
# lst4 = (3, lst5)
# lst3 = (2, lst4)
# lst2 = (8, lst3)
# lst1 = (5, lst2)
# # Une autre manière plus imbriquée pour obtenir le même résultat
# lst = (5, (8, (2, (3, ()))))
# list0 = insererEnTete(lst1, 2)
# print(list0)
# list1 = supprimerTete(list0)

# print(list1)
# print(list1[1:])
# print(len(list1[1:]))
# print(longueur(list1))






def listeVide():
    """Créer une liste vide"""
    return []

def estListeVide(L):
    return len(L) == 0
    """Tester si la liste est vide"""
    ...
    
def insererEnTete(L, x):
    """Ajouter un élément x en tête de la liste L"""
    L.append(x)
    return L

def supprimerTete(L):
    """Supprimer la tête de la liste L et renvoyer cette tête"""
    # Utilisez les exceptions pour gérer la liste vide !   
    if len(L) == 0:
        pass
    else:
        L.pop(0)
        return L
    
def longueur(L):
    return len(L)
    

lst = [1, 3, 5, 5]
lst = insererEnTete(lst, 2)
print(lst)
lst = supprimerTete(lst)
print(lst)

print(longueur(lst))