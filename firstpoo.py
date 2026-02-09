class Personne : 
    def __init__(self, nom:str = "", age:int = 0):
        self.nom = nom
        self.age = age
        if nom == "":
            self.Demandernom()



    def Sepresenter(self):
        
        message = "Votre nom est : " + self.nom
        if self.age == 0:
            print(f"{message} ")
        else:
            print(f"{message}, Vous avez: {self.age} ans")
            if self.estMajeur():
                print("Bravo vous etes Majeur")
            else:
                print("Vous etes mineur !!! ")

        

    def estMajeur(self):
        if self.age >= 18:
            return True
        return False 



    def Demandernom(self):
        self.nom = input("Votre nom please: ")
        
        





personne1 = Personne("Yahya",20)
personne1.Sepresenter()
# print(personne1.Sepresenter()) -> return None

#### 

personne2 = Personne("Mamy Niang",15)
personne2.Sepresenter()

####

personne3 = Personne()
personne3.Sepresenter()
# print(personne2.Sepresenter()) -> None
# print("estMajeur :", personne1.estMajeur())
# print("estMajeur: ", personne2.estMajeur())
