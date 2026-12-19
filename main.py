import sys
from pathlib import Path

from csv_reader import (
    charger_csv,
    CsvException,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


def main():
    chemin = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("articles.csv")
    try:
        articles = charger_csv(chemin)
        for article in articles:
            print(f"{article['id']} - {article['nom']} : {article['prix']:.2f} €")
    except FichierIntrouvableException as erreur:
        print("Fichier absent :", erreur)
    except LigneInvalideException as erreur:
        print("Format invalide :", erreur)
    except PrixNegatifException as erreur:
        print("Prix invalide :", erreur)
    except CsvException as erreur:
        print("Erreur CSV :", erreur)


if __name__ == "__main__":
    main()
