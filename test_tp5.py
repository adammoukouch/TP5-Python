import unittest
from contextlib import redirect_stdout
from io import StringIO

from compte_bancaire import CompteBancaire, SoldeInsuffisantException
from reservation import (
    Evenement,
    CapaciteDepasseeException,
    NombreInvalideException,
    NomClientInvalideException
)


class TestCompte(unittest.TestCase):
    def test_retrait(self):
        compte = CompteBancaire("Ali", 100)
        compte.deposer(50)
        compte.retirer(30)
        self.assertEqual(compte.solde, 120)
        with self.assertRaises(SoldeInsuffisantException):
            compte.retirer(200)
        self.assertEqual(compte.solde, 120)


class TestReservation(unittest.TestCase):
    def test_reservation(self):
        evenement = Evenement("Concert", 5)
        with redirect_stdout(StringIO()):
            evenement.reserver("Sara", 2)
        self.assertEqual(evenement.places_reservees, 2)
        with self.assertRaises(CapaciteDepasseeException):
            evenement.reserver("Ali", 4)
        with self.assertRaises(NombreInvalideException):
            evenement.reserver("Ali", 0)
        with self.assertRaises(NomClientInvalideException):
            evenement.reserver("", 1)
        self.assertEqual(evenement.places_reservees, 2)


if __name__ == "__main__":
    unittest.main()
