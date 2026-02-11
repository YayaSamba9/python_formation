# POO EXERCICE DE MISE EN SITUATION 2
class Personne:
    def __init__(self, nom: str, age: int =0):
        self.nom = nom   # crée une variable d'instance : nom
        self.age = age
        print("Constructeur personne " + self.nom)

    def SePresenter(self, age: int):
        print("Bonjour, je m'appelle " + self.nom + ", j'ai " + str(age) + " ans")
        vie = "majeur" if self.EstMajeur() else "mineur"
        print("Je suis " + vie)
        print()

    def EstMajeur(self):
        return self.age >= 18

personne1 = Personne("Jean")
personne1.SePresenter(25)

personne2 = Personne("Emilie")
personne2.SePresenter(17)