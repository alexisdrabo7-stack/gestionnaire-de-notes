from notes import *
from stockage import *

all_matieres = Storage.charge(Storage, Matiere)

def verify_matter_exist(func):
    def wrapper(*args, **kwargs):
        matter = args[0]
        if not matter:
            raise Exception("La matière à laquelle vous souhaitez accéder n'existe pas.")
        result = func(*args, **kwargs)
        return result
    return wrapper

def add_matiere(title, coeff):
    try:
        coef = int(coeff)
        matiere = Matiere(title, coef)
        all_matieres.append(matiere)
        Storage.save(Storage, all_matieres)
        return f"✅ La matière {matiere.titre.upper()} a été ajoutée avec succès ✅"
    except ValueError:
        raise Exception("Le coefficient entré est invalide.")

@verify_matter_exist        
def add_note(matiere, note, numero):
    try:
        if not matiere in all_matieres:
            raise Exception(f"La matière {matiere.titre} n'existe pas.")
        note = float(note)
        for matter in all_matieres:
            if matter == matiere: 
                result = matiere.add_note(note, numero)
                Storage.save(Storage, all_matieres)
                return result
    except ValueError:
        raise Exception("la note entrée est invalide.")
@verify_matter_exist
def delete_note(matter, note) -> str:
    if not note in matter.notes.keys():
        raise Exception(f"la note {note} n'existe pas.")
    del matter.notes[note]
    Storage.save(Storage, all_matieres)
    return f"la note {note} a ete supprime."

@verify_matter_exist
def modify_note(matter, note_number, note):
    try:
        if not note_number in ["1", "2", "3"]:
            raise Exception("Le numéro de la note entrée est invalide (doit etre compris entre 1, 2 et 3).")
        result = matter.modify_note(note_number, note)
        Storage.save(Storage, all_matieres)
        return result
        
    except (ValueError, KeyError):
        raise Exception("Numéro de la matière ou de la note invalide.")

@verify_matter_exist
def delete(matter):
    while True:
        action = input(f"Voulez vous vraiment supprimer la matière {matter.titre}? (oui/non): ").lower()
        if action == 'non':
            return f"❌ la matière {matter.titre.upper()} n'a pas été supprimée ❌"
        elif action == 'oui':
            all_matieres.remove(matter) 
            Storage.save(Storage, all_matieres)
            return f"✅ La matière {matter.titre.upper()} a été supprimée avec succès ✅"
            
        else:
            print("Entrée invalide")
            continue
        
@verify_matter_exist
def calcul_average(matter):
    average = matter.calcul_average()
    Storage.save(Storage, all_matieres)
    return average

@verify_matter_exist
def calcul_weighted(matter):
    weighted = matter.coeff * matter.average
    matter.weighted = weighted
    Storage.save(Storage, all_matieres)
    return weighted
    
def general_average() -> float:
    all_weighted = []
    all_coeff = []
    for matter in all_matieres:
        calcul_average(matter)  
        calcul_weighted(matter)
        all_weighted.append(matter.weighted)
        all_coeff.append(matter.coeff)
    average = sum(all_weighted) / sum(all_coeff)
    return average
