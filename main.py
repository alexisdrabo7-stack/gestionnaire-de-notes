from notes import *
from stockage import *

all_matieres = Storage.charge(Storage, Matiere)

def add_matiere(title, coeff):
    try:
        coef = int(coeff)
        matiere = Matiere(title, coef)
        all_matieres.append(matiere)
        Storage.save(Storage, all_matieres)
    except ValueError:
        raise Exception("Le coefficient entré est invalide.")
        
def add_note(note, matiere, numero):
    try:
        note = int(note)
        Note.add_note(Note, note, matiere, numero)
    except ValueError:
        raise Exception("la note entrée est invalide.")

add_note(17, all_matieres[0], '1')