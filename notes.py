from stockage import *

class Matiere:
    def __init__(self, titre, coeff, notes=None, average=0):
        self.titre = titre
        self.coeff = coeff
        self.notes = {} if not notes else notes
        self.average = average
    
    def to_dict(self):
        return {
            'titre': self.titre,
            'coeff': self.coeff,
            'notes': self.notes,
            'moyenne': self.average
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["titre"],
            data["coeff"],
            data["notes"],
            data["moyenne"],
        )
    
    def add_note(self, note, numero):
        if not self.valide_note(note):
            raise Exception("La note entée est invalide (doit être entre 0 et 20).")
        if not numero in ["1", "2", "3"]:
            raise Exception("Le numéro de la note entrée est invalide (doit etre compris entre 1, 2 et 3).")
        note_key = f"note{numero}"
        self.notes[note_key] = note
    
    def valide_note(self, note):
        try:
            note = int(note)
            if 0 <= note <=20:
                return True
            else:
                return False
        except ValueError:
            return False
    
    def calcul_average(self):
        average = sum(self.notes.values())/len(self.notes) if self.notes else 0
        
        return average

a = Matiere('pc', 5)
#a.add_note(15, "1")
#a.add_note(16, '2')
b = a.calcul_average()
print(b)


