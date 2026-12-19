# TP 5 - Exceptions

Ce TP montre comment utiliser des exceptions en Python.

## Fichiers

- compte_bancaire.py : compte et retrait avec une exception.
- reservation.py : reservation de places pour un evenement.
- csv_reader.py : lecture et verification du fichier CSV.
- main.py : lance la lecture du CSV.
- articles.csv : exemple de trois articles.
- tests_csv.py et test_tp5.py : tests automatiques.

## Execution

Ouvrir PowerShell dans ce dossier, puis lancer :

```powershell
python compte_bancaire.py
python reservation.py
python main.py
```

Pour lire un autre fichier CSV :

```powershell
python main.py mon_fichier.csv
```

Le fichier doit avoir les colonnes id, nom et prix, separees par un point virgule.

## Tests

```powershell
python -m unittest discover -v
```
