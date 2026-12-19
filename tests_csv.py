import tempfile
import unittest
from pathlib import Path

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCsv(unittest.TestCase):
    def setUp(self):
        self.dossier = tempfile.TemporaryDirectory()
        self.addCleanup(self.dossier.cleanup)
        self.chemin = Path(self.dossier.name) / "articles.csv"

    def ecrire(self, contenu):
        self.chemin.write_text(contenu, encoding="utf-8")

    def test_csv_valide(self):
        self.ecrire("id;nom;prix\n1;Clavier;89.99\n\n2;Souris;24.5\n3;Ecran;180\n")
        articles = charger_csv(self.chemin)
        self.assertEqual(len(articles), 3)
        self.assertEqual(articles[0], {"id": 1, "nom": "Clavier", "prix": 89.99})

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv(self.chemin)

    def test_prix_texte(self):
        self.ecrire("id;nom;prix\n1;Clavier;abc\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)

    def test_prix_negatif(self):
        self.ecrire("id;nom;prix\n1;Clavier;-10\n")
        with self.assertRaises(PrixNegatifException):
            charger_csv(self.chemin)

    def test_colonnes_invalides(self):
        self.ecrire("id;nom;prix\n1;Clavier\n")
        with self.assertRaises(LigneInvalideException):
            charger_csv(self.chemin)


if __name__ == "__main__":
    unittest.main()
