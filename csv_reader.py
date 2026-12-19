import csv
import math


class CsvException(Exception):
    pass


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []
    try:
        with open(chemin, encoding="utf-8-sig", newline="") as fichier:
            lecteur = csv.reader(fichier, delimiter=";", strict=True)
            entete_lue = False
            for ligne in lecteur:
                if not ligne or all(not valeur.strip() for valeur in ligne):
                    continue
                valeurs = [valeur.strip() for valeur in ligne]
                if not entete_lue:
                    if valeurs != ["id", "nom", "prix"]:
                        raise LigneInvalideException("En-tête attendu : id;nom;prix.")
                    entete_lue = True
                    continue
                if len(valeurs) != 3 or not valeurs[1]:
                    raise LigneInvalideException(f"Ligne {lecteur.line_num} invalide.")
                try:
                    identifiant = int(valeurs[0])
                    prix = float(valeurs[2])
                except ValueError as erreur:
                    raise LigneInvalideException(f"Ligne {lecteur.line_num} : id ou prix invalide.") from erreur
                if not math.isfinite(prix):
                    raise LigneInvalideException(f"Ligne {lecteur.line_num} : prix invalide.")
                if prix <= 0:
                    raise PrixNegatifException(f"Ligne {lecteur.line_num} : le prix doit être positif.")
                articles.append({"id": identifiant, "nom": valeurs[1], "prix": prix})
            if not entete_lue:
                raise LigneInvalideException("En-tête manquant.")
    except FileNotFoundError as erreur:
        raise FichierIntrouvableException("Fichier introuvable.") from erreur
    except csv.Error as erreur:
        raise LigneInvalideException("Format CSV invalide.") from erreur
    except OSError as erreur:
        raise CsvException("Impossible de lire le fichier.") from erreur
    return articles
