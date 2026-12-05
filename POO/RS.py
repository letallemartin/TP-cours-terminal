class Utilisateur:
	def __init__(self, nom):
		self.nom = nom
		self.amis = []
		self.posts = []
	
	def ajouter_ami(self, autre):
		if autre not in self.amis and autre.nom != self.nom:
			self.amis.append(autre)
			autre.amis.append(self)
	
	def afficher_amis(self):
		list = [amie.nom for amie in self.amis]
		if len(self.amis) == 0:
			print("pas d'amis !!!")
		else:
			print(list)
	
	def __repr__(self):
		list = [amie.nom for amie in self.amis]
		if len(self.amis) == 0:
			return f"rien !!! "
		return str(list)
	
	def publier(self, message):
		post = Post(self, message, [])
		self.posts.append(post)
		return post
	
	def afficher_posts(self):
		liste = []
		if len(self.posts) > 0:
			for post in self.posts:
				liste = [f"{post.message} / likes: "]
				if len(post.likes) > 0:
					for likes in post.likes:
						liste.append(str(likes.nom))
		print(liste)
	
	def retirer_ami(self, autre):
		if autre in self.amis:
			autre.amis.remove(self)
			self.amis.remove(autre)

	def actualité(self):
		for amie in self.amis:
			amie.afficher_posts()



# alice = Utilisateur("Alice")
# bob = Utilisateur("Bob")
# chloe = Utilisateur("Chloé")
# david = Utilisateur("David")
# alice.ajouter_ami(bob) # Alice <-> Bob
# bob.ajouter_ami(chloe) # Bob <-> Chloé
# alice.ajouter_ami(chloe) # Alice <-> Chloé

# alice.afficher_amis() # attendu : Bob, Chloé
# bob.afficher_amis() # attendu : Alice, Chloé
# chloe.afficher_amis() # attendu : Alice, Bob
# david.afficher_amis() # attendu : n'a pas encore d'ami



# list1 = []
# 		if len(self.amis) == 0:
# 			return f"rien !!! "
# 		for am in self.amis:
# 			list1.append(str(am))
# 		return str(list)

class Post:
	def __init__(self, auteur, message, likes):
		self.auteur = auteur
		self.message = message
		self.likes = likes
	
	def liker(self, utilisateur):
		if utilisateur not in self.likes and self.auteur.nom != utilisateur.nom:
			self.likes.append(utilisateur)
	
	def __repr__(self):
		if len(self.likes) == 0:
			return f"rien !!! "
		list1 = [amie.nom for amie in self.likes]
		return str(list1)




print("utilisateur")
alice = Utilisateur("Alice")
bob = Utilisateur("Bob")
chloe = Utilisateur("Chloé")
david = Utilisateur("David")


alice.ajouter_ami(chloe)

bob.ajouter_ami(david)
bob.ajouter_ami(alice)

chloe.ajouter_ami(david)
chloe.ajouter_ami(bob)

post1 = alice.publier("salut")
post2 = chloe.publier("babouche !!!")

post2.liker(bob)
post2.liker(alice)

post1.liker(chloe)
post1.liker(bob)



alice.actualité()