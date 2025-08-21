import wave
import contextlib
import os
import datetime
def duree_signal(chemin_fichier):
    with contextlib.closing(wave.open(chemin_fichier, 'r')) as f:
        nbr_echantillons = f.getnframes()
        frequence_echantillonage = f.getframerate()
        duree = nbr_echantillons / float(frequence_echantillonage)
    return duree
def nbr_echant_signal(chemin_fichier):
    with contextlib.closing(wave.open(chemin_fichier, 'r')) as f:
        nbr_echantillons = f.getnframes()
    return nbr_echantillons

def frequence_echant_signal(chemin_fichier):
    with contextlib.closing(wave.open(chemin_fichier, 'r')) as f:
        frequence_echantillonage = f.getframerate()
    return frequence_echantillonage
def get_chemin(dossier,fichier):
    chemin = os.path.join(dossier, fichier)
    return chemin

def get_date_creation_fichier(chemin):
    timestamp_creation = os.path.getctime(chemin)
    date_creation = datetime.datetime.fromtimestamp(timestamp_creation)
    return date_creation

def get_taille(chemin):
    taille = os.path.getsize(chemin)
    return taille/1024