class Pile:
    def __init__(self, valeur):
        self.valeur = valeur

    def empiler(self, x):
        self.valeur.append(x)

    def taille(self):
        return len(self.valeur)

    def est_vide(self):
        return len(self.valeur) == 0

    def lireSommet(self):
        if len(self.valeur) > 0:
            return self.valeur[len(self.valeur) - 1]

    def depiler(self):
        if len(self.valeur) > 0:
            self.valeur.pop(len(self.valeur) - 1)
        else:
            print("error empty list !!!")

    def  __str__(self):
        affichage = []
        for elem in range(len(self.valeur)):
            affichage.append(self.valeur[elem])
            if elem < len(self.valeur) - 1:
                 affichage.append('|')
        return str(affichage)

def estOperateur(c):
    liste = ["+", "-", "*", "/"]
    if c in liste:
        return True
    return False

def calcul(op, a, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b

def npi(s):
    pile = Pile([])
    for i in s:
        if not estOperateur(i):
            pile.valeur.append(int(i))
        else:
            nb1 = pile.lireSommet()
            pile.depiler()
            nb2 = pile.lireSommet()
            pile.depiler()
            res = calcul(i, nb1, nb2)
            pile.valeur.append(res)
    print(pile)


# pile = Pile([])
# pile.empiler(1)
# pile.empiler(5)
# pile.empiler(32)
# print(pile)

class Navigateur:
    def __init__(self):
        self.pile = Pile([])
        self.page_actuelle = ""

    def visiter(self, url):
        self.pile.empiler(url)
        self.page_actuelle = self.pile.lireSommet()

    def retour(self):
        self.pile.depiler()
        self.page_actuelle = self.pile.lireSommet()
        print(self.page_actuelle)

    def afficher_page_actuelle(self):
        print(self.page_actuelle)
    



nav = Navigateur()
nav.visiter("https://google.com")
nav.visiter("https://youtube.com")
nav.visiter("https://wikipedia.com")
nav.afficher_page_actuelle()
nav.retour()
nav.afficher_page_actuelle()
nav.retour()
nav.afficher_page_actuelle()