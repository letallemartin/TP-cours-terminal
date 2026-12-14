def compte_ouvrante(txt):
    nb = 0
    for i in txt:
        if i == "(":
           nb += 1
    return nb 

def compte_fermante(txt):
    nb = 0
    for i in txt:
        if i == ")":
            nb += 1
    return nb 

def bon_compte(txt):
    fermante = compte_fermante(txt)
    ouvrante = compte_ouvrante(txt)
    if fermante == ouvrante:
        return True 
    return False

class Pile:
    def __init__(self):
        self.contenu = []
    
        def est_vide(self):
            return len(self.contenu) == 0
     
        def empiler(self, elt):
            self.contenu.append(elt)
     
        def depiler(self):
            if self.est_vide():
                return "La pile est vide."
            return self.contenu.pop(len(self.contenu) - 1)