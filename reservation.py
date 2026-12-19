class ReservationException(Exception):
    pass


class CapaciteDepasseeException(ReservationException):
    pass


class NombreInvalideException(ReservationException):
    pass


class NomClientInvalideException(ReservationException):
    pass


class Evenement:
    def __init__(self, nom, capacite):
        self.nom = nom
        self.capacite = capacite
        self.places_reservees = 0

    def reserver(self, nom_client, nb_places):
        if not nom_client.strip():
            raise NomClientInvalideException("Nom du client requis.")
        if not isinstance(nb_places, int) or nb_places <= 0:
            raise NombreInvalideException("Nombre de places invalide.")
        if self.places_reservees + nb_places > self.capacite:
            raise CapaciteDepasseeException("Capacité dépassée.")
        self.places_reservees += nb_places
        print(f"Réservation confirmée pour {nom_client} ({nb_places} places).")

    def afficher(self):
        print(f"Événement: {self.nom} — {self.places_reservees}/{self.capacite} places réservées")


if __name__ == "__main__":
    evenement = Evenement("Concert", 5)
    try:
        evenement.reserver("Yassir", 2)
        evenement.reserver("", 1)
    except ReservationException as erreur:
        print("Erreur :", erreur)
    evenement.afficher()
