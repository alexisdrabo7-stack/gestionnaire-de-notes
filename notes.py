from stockage import *

class Matiere:
    def __init__(self, titre, coeff, notes=None, average=0, weighted=0):
        self.titre = titre
        self.coeff = coeff
        self.notes = {} if not notes else notes
        self.average = average
        self.weighted = weighted
    
    def to_dict(self):
        return {
            'titre': self.titre,
            'coeff': self.coeff,
            'notes': self.notes,
            'average': self.average,
            'weighted': self.weighted
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["titre"],
            data["coeff"],
            data["notes"],
            data["average"],
            data["weighted"],
        )
    
    def add_note(self, note, numero):
        if not self.valide_note(note):
            raise Exception("La note entée est invalide (doit être entre 0 et 20).")
        if not numero in ["1", "2", "3"]:
            raise Exception("Le numéro de la note entrée est invalide (doit etre compris entre 1, 2 et 3).")
        note_key = f"note{numero}"
        self.notes[note_key] = note
        return f"✅ La {note_key} a été ajoutée avec succès ✅"
        
    def modify_note(self, note_index, note):
        note = float(note)
        if not self.valide_note(note):
            raise Exception("La note entée est invalide (doit être entre 0 et 20).")
        note_key = f"note{note_index}"
        if not note_key in self.notes.keys():
            raise Exception("La note choisie n'existe pas.")
        self.notes[note_key] = note
        return f"✅ La {note_key} a été modifiée avec succès ✅"
    
    def valide_note(self, note):
        try:
            note = float(note)
            if 0 <= note <=20:
                return True
            else:
                return False
        except ValueError:
            return False
    
    def calcul_average(self):
        if not self.notes:
            return 0
        average = sum(self.notes.values()) / len(self.notes)
        self.average = average
        return average

