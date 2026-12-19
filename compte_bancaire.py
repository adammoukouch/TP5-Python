class SoldeInsuffisantException(Exception):
    pass


class CompteBancaire:
    def __init__(self, nom, solde=0):
        self.nom = nom
        self.solde = solde

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        self.solde += montant

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif.")
        if montant > self.solde:
            raise SoldeInsuffisantException("Solde insuffisant pour ce retrait.")
        self.solde -= montant

    def afficher(self):
        print(f"Compte: {self.nom}, Solde: {self.solde} €")


if __name__ == "__main__":
    compte = CompteBancaire("Alice", 100)
    compte.afficher()
    try:
        compte.retirer(150)
    except SoldeInsuffisantException as erreur:
        print("Erreur :", erreur)
