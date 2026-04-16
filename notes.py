from stockage import *

class Matiere:
    def __init__(self, titre, coeff, notes={}):
        self.titre = titre
        self.coeff = coeff
        self.notes = notes
    
    def to_dict(self):
        return {
            'titre': self.titre,
            'coeff': self.coeff,
            'notes': self.notes
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["titre"],
            data["coeff"],
            data["notes"],
        )
    
    

class Note:
    db = Storage
    matieres = db.charge(db, Matiere)
    def valide_note(self, note):
        try:
            note = int(note)
            if 0 <= note <=20:
                return True
            else:
                return False
        except ValueError:
            return False
    
    def add_note(self, note, matiere, numero):
    # matiere est un dictionnaire
        note_valide = self.valide_note(self, note)
        if not note_valide:
            raise Exception("La note entée est invalide.")
        for object in self.matieres:
            if object == matiere:
                if object == '1':
                    object.notes["note1"] = note
                elif numero == '2':
                    object.notes['note2'] = note
                elif numero == '3':
                    object.notes['note3'] = note
                else:
                    raise Exception("Le numero de la note entrée est invalide")
        self.db.save(self.db, self.matieres)
        
    def modifier(self, note, matiere, numero):
        try:
            pass
        except:
            pass




