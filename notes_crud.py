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
        if not matiere in all_matieres:
            raise Exception(f"La matière {matiere.titre} n'existe pas.")
        note = int(note)
        for matter in all_matieres:
            if matter == matiere: 
                matiere.add_note(note, numero)
                Storage.save(Storage, all_matieres)
    except ValueError:
        raise Exception("la note entrée est invalide.")

def modify_note(note_number, note, index):
    try:
        if not note_number in ["1", "2", "3"]:
            raise Exception("Le numéro de la note entrée est invalide (doit etre compris entre 1, 2 et 3).")
        index = int(index)
        matter = all_matieres[index]
        note_key = f"note{note_number}"
        matter.notes[note_key] = note
        Storage.save(Storage, all_matieres)
    except (ValueError, KeyError):
        raise Exception("Numéro de la matière ou de la note invalide.")


def delete(index):
    try:
        index = int(index)
        matter = all_matieres[index]
        while True:
            action = input(f"Voulez vous vraiment supprimer la matière {matter.titre}? (oui/non): ").lower()
            if action == 'non':
                break
            elif action == 'oui':
                all_matieres.remove(matter) 
                Storage.save(Storage, all_matieres)
                break
            else:
                print("Entrée invalide")
                continue
    except (ValueError, KeyError):
        raise Exception("Numéro de la matière ou de la note invalide.")
    
#modify_note('1', 14, 0)
#delete(1)
display_matter_notes(0)
'''a = all_matieres[0]
print(a.notes.values)'''