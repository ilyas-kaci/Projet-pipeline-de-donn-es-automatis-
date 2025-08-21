from Fonctions_Projet_siter import duree_signal, nbr_echant_signal,frequence_echant_signal,get_chemin
import wave
import contextlib
import os
import datetime
from Fonctions_Projet_siter import get_chemin,get_taille,get_date_creation_fichier,nbr_echant_signal,frequence_echant_signal,duree_signal
import pyodbc

# Partie Automatisation

les_noms_fichiers = []
les_chemins_fichiers = []
les_tailles = []
nombre_echant = []
frequence = []
date_creation_fichier = []
types = []
duree_enregistrement =[]

racine = r"C:\Users\admin\Desktop\croped_audios"
phone = "phone"
dict = "dicta"
for dossier_actuel,les_sous_dossiers, les_fichiers in os.walk(racine):
        for le_fichier in les_fichiers:
            if dict.lower() in le_fichier.lower() :
                types.append("dictaphone")
                chemin =get_chemin(dossier_actuel,le_fichier)
                taille = get_taille(chemin)
                date = get_date_creation_fichier(chemin)
                nombre =nbr_echant_signal(chemin)
                fe = frequence_echant_signal(chemin)
                duree = duree_signal(chemin)
                les_chemins_fichiers.append(chemin)
                les_noms_fichiers.append(le_fichier)
                les_tailles.append(taille)
                date_creation_fichier.append(date)
                nombre_echant.append(nombre)
                frequence.append(fe)
                duree_enregistrement.append(duree)
            else:
                types.append("téléphone")
                chemin = get_chemin(dossier_actuel,le_fichier)
                taille = get_taille(chemin)
                date = get_date_creation_fichier(chemin)
                nombre =nbr_echant_signal(chemin)
                fe = frequence_echant_signal(chemin)
                duree = duree_signal(chemin)
                les_chemins_fichiers.append(chemin)
                les_noms_fichiers.append(le_fichier)
                les_tailles.append(taille)
                date_creation_fichier.append(date)
                nombre_echant.append(nombre)
                frequence.append(fe)
                duree_enregistrement.append(duree)





print(types)
print(les_noms_fichiers)
print(les_chemins_fichiers)
print(les_tailles)
print(date_creation_fichier)
print(nombre_echant)
print(frequence)
print(duree_enregistrement)
grande_liste = [types,les_noms_fichiers,les_chemins_fichiers,les_tailles,date_creation_fichier,nombre_echant,frequence,duree_enregistrement]
for i in grande_liste :
    print(len(i))
for date in date_creation_fichier:
    print(date, type(date))

# Partie commande SQL

server = r"DESKTOP-R9CTCLL\SQLEXPRESS"

connexion_string = (r"DRIVER={ODBC Driver 18 for SQL Server};"
                    fr"SERVER={server};"
                    r"DATABASE=Base_projet_siter;"
                    r"Trusted_Connection=yes;"
                    r"TrustServerCertificate=yes")
connexion = pyodbc.connect(connexion_string)

cursor = connexion.cursor()

cursor.execute("""
IF OBJECT_ID('Audios', 'U') IS NULL
BEGIN
    CREATE TABLE Audios (
        id INT IDENTITY(1,1) PRIMARY KEY,
        nom_fichier VARCHAR(255),
        chemin VARCHAR(500),
        taille_ko FLOAT,
        date_creation DATETIME,
        type_enregistrement VARCHAR(50),
        fréquence_Hz INT,
        nombre_echant INT,
        durée_sec FLOAT

    );
END
""")

connexion.commit()
#pour vider la table si on relance notre programme a chaque fois ca va éviter de mettre les meme élement dans notre table Sql
# mais si on ne lance qu'une fois notre programme ces 2 lignes ne sont pas nécéssaires
cursor.execute("DELETE FROM Audios")
connexion.commit()

for les_noms_fichiers,les_chemins_fichiers,les_tailles,date_creation_fichier,types,frequence,nombre_echant,duree_enregistrement in zip(
les_noms_fichiers,les_chemins_fichiers,les_tailles,date_creation_fichier,types,frequence,nombre_echant,duree_enregistrement) :
    cursor.execute("""
            INSERT INTO Audios (nom_fichier, chemin, taille_ko, date_creation, type_enregistrement,fréquence_Hz,nombre_echant,durée_sec)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (les_noms_fichiers, les_chemins_fichiers, les_tailles, date_creation_fichier, types,frequence,nombre_echant,duree_enregistrement))

connexion.commit()
cursor.close()

