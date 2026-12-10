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
    L.inssert(0, x)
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

    




class Maillon:
    def __init__(self, valeur, suivant = None,prec = None):
        self.valeur = valeur
        self.suivant = suivant
        self.prec = prec
    
    def getValeur(self):
        return self.valeur

    def getPrec(self):
            return self.prec 
    
    def getSuivante(self):
        return self.suivant 
    
    def getprec(self):
        return self.suivant 

class ListeChainee:
    def __init__(self, tete = None, queu = None):
        self.tete = tete
        self.queu = queu
    
    def estVide(self):
        return self.tete == None

    def insererEnTete(self, x):
        if self.tete == None:
            self.tete = Maillon(x, None)
            self.queu = self.tete
        else:
            ancien = self.tete
            self.tete = Maillon(x, self.tete)
            ancien.prec = self.tete
            
            
    
    def inssertqueu(self, x):
        actuel = self.tete
        while actuel.suivant != None:
            actuel = actuel.suivant
        actuel.suivant = Maillon(x, None)
        
    
    def supprqueu(self):
        actuel = self.tete
        while actuel.suivant != None:
            actuel = actuel.suivant
        actuel = None
    
    def supprimerTete(self):
            if self.tete != None:
                self.tete = self.tete.suivant
                self.tete.prec = None
            
    
    def longueur(self):
        actuel = self.tete
        nb = 0
        while actuel != None:
            nb += 1
            actuel = actuel.suivant
        print(nb)
    
    def afficher(self):
        liste = []
        actuel = self.tete
        while actuel != None:
            liste.append(actuel.valeur)
            actuel = actuel.suivant
        print(liste)
    
    def inserer(self, indice, x):
        actuel = self.tete
        i = 1
        if actuel == None or indice == 0:
            self.insererEnTete(x)
        else:
            while indice != i and actuel.suivant != None:
                i += 1
                actuel = actuel.suivant
            maillon =  Maillon(x, actuel.suivant, actuel)
            if actuel.suivant != None:
                actuel.suivant.prec = maillon
            else:
                self.queu = maillon
            actuel.suivant = maillon
    
    
            
    def supprimerind(self,indice):
        actuel = self.tete
        while indice != 1 and actuel != None:
                actuel = actuel.suivant
                indice -= 1
        actuel.suivant = actuel.suivant.suivant
            
        
        
 # 2 pointe vers m3
# m4 = Maillon(14, None)
# m3 = Maillon(3, m4) # dernier maillon donc queue vide
# m2 = Maillon(23, m3) # 2 pointe vers m3
# m1 = Maillon(51, m2) # 1 pointe vers m2
# # parcours manuel, nous implémenterons ces méthodes dans la question 12
# print(m1.getValeur()) # affiche la valeur de m1
# print(m1.getSuivante().getValeur()) # affiche la valeur de m2
# print(m1.getSuivante().getSuivante().getValeur()) # affiche la valeur de
# print(m1.getSuivante().getSuivante().getSuivante().getValeur()) # affiche la valeur de
# # on crée manuellement les maillons de la liste 1 -> 2 -> 3
# # parcours manuel, nous implémenterons ces méthodes dans la question 12

chaine = ListeChainee()
chaine.estVide()
chaine.insererEnTete(3)
chaine.estVide()
chaine.insererEnTete(5)
chaine.insererEnTete(8)
chaine.afficher()
chaine.longueur()

chaine.supprimerTete()

chaine.afficher()
chaine.longueur()

chaine.inserer(1, 20)
chaine.afficher()

#chaine.supprimer(1)
chaine.afficher()

chaine.inssertqueu(1)

chaine.afficher()