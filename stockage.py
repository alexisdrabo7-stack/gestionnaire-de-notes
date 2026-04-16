import json

class Storage:
    def save(self, sauver):
        with open("notes_db.json", 'w') as file:
            json.dump([sauve.to_dict() for sauve in sauver], file, indent=4)
            
    def charge(self, cls):
        try:
            with open("notes_db.json", 'r') as file:
                data = json.load(file)
                if not data:
                    raise Exception("Il n'y a aucune matiere")
                return [cls.from_dict(donnee) for donnee in data]
        except (json.decoder.JSONDecodeError, FileNotFoundError):
            return []